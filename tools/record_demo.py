"""Graba una ejecución real de los 15 escenarios en un escritorio aislado de Linux.

Requiere Selenium, FFmpeg y una pantalla X11 (por ejemplo, xvfb-run).
No sustituye las pruebas: reutiliza sus aserciones y su generador de reportes.
"""
from __future__ import annotations

from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from run_tests import EvidenceResult, report
from tests.test_selenium import SeleniumTests

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'videos'


def browser(x, width):
    options = webdriver.ChromeOptions()
    options.browser_version = 'stable'
    options.add_argument('--no-first-run')
    options.add_argument('--disable-search-engine-choice-screen')
    options.add_experimental_option('prefs', {'credentials_enable_service': False,
                                               'profile.password_manager_enabled': False})
    driver = webdriver.Chrome(options=options)
    driver.set_window_position(x, 0)
    driver.set_window_size(width, 1050)
    return driver


class VideoTests(SeleniumTests):
    def setUp(self):
        super().setUp()
        self.driver.set_window_position(0, 0)
        self.driver.set_window_size(1280, 1020)


class ProgressResult(EvidenceResult):
    progress_file = None
    cases = []
    current = None

    def write_progress(self, phase):
        data = dict(phase=phase, current=self.current, cases=self.cases,
                    results=[{k:row.get(k) for k in ['id','status','seconds']} for row in self.records])
        temp = self.progress_file.with_suffix('.tmp')
        temp.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
        temp.replace(self.progress_file)

    def startTest(self, test):
        self.current = getattr(getattr(test, test._testMethodName), 'scenario', {})
        super().startTest(test)
        self.write_progress('Ejecución en curso')

    def evidence(self, test, status, detail=''):
        super().evidence(test, status, detail)
        self.write_progress('Ejecución en curso')


PANEL = '''<!doctype html><html lang="es"><meta charset="utf-8"><title>Seguimiento de Selenium</title>
<style>*{box-sizing:border-box}body{margin:0;padding:24px 22px;font:16px Arial,sans-serif;background:#edf3ef;color:#17302a}h1{font-size:26px;margin:12px 0}h2{font-size:18px;margin:12px 0}.small{font-size:13px;color:#566a60;line-height:1.5}.card{background:white;border:1px solid #dbe3dc;border-radius:12px;padding:16px;margin:18px 0}.score{font-size:28px;font-weight:bold;color:#206348}li{padding:5px 0;font-size:14px;line-height:1.35}.pass{color:#206348}.current{font-weight:bold;color:#1749a0}ol{padding-left:24px}.note{margin-top:18px;font-size:13px;line-height:1.5}</style>
<small>PROGRAMACIÓN III · TAREA 4</small><h1>Pruebas con Selenium</h1><p class="small">Ángel Javier Ureña Valenzuela<br>Matrícula 2025-1024</p>
<div class="card"><div id="score" class="score">0 / 15 aprobados</div><p id="phase">Preparando la ejecución</p><h2 id="current">Login y operaciones CRUD</h2><p id="kind" class="small">Cinco historias · Tres escenarios por historia</p></div><ol id="cases"></ol>
<p class="note">Grabación continua de una ejecución real, sin narración. Entorno de grabación: Chrome en Linux. El proyecto también fue verificado en Windows y macOS.</p>
<script>async function refresh(){try{const r=await fetch('/progress.json?t='+Date.now(),{cache:'no-store'});const d=await r.json();const passed=d.results.filter(x=>x.status==='APROBADO').length;document.getElementById('score').textContent=passed+' / 15 aprobados';document.getElementById('phase').textContent=d.phase;document.getElementById('current').textContent=d.current?d.current.id+' · '+d.current.title:'Login y operaciones CRUD';document.getElementById('kind').textContent=d.current?d.current.story+' · '+d.current.kind:'Cinco historias · Tres escenarios por historia';const list=document.getElementById('cases');list.replaceChildren();for(const c of d.cases){const row=document.createElement('li');const result=d.results.find(x=>x.id===c.id);row.textContent=c.id+' · '+c.title+(result?' · '+result.status:'');row.className=result&&result.status==='APROBADO'?'pass':d.current&&d.current.id===c.id?'current':'';list.append(row)}}catch(e){}}refresh();setInterval(refresh,300);</script></html>'''
INTRO = '''<!doctype html><html lang="es"><meta charset="utf-8"><title>Demostración de pruebas automatizadas</title><style>body{margin:0;background:#f3f6f2;color:#17302a;font:22px Arial,sans-serif}main{max-width:960px;margin:115px auto;padding:40px}small{font-size:17px;color:#61716b}h1{font-size:54px;line-height:1.1;margin:25px 0}p,li{line-height:1.6}.rule{margin-top:35px;border-top:1px solid #dbe3dc;padding-top:24px;font-size:19px}</style><main><small>PROGRAMACIÓN III · TAREA 4</small><h1>Pruebas automatizadas<br>del catálogo de productos</h1><p>Ángel Javier Ureña Valenzuela · 2025-1024</p><ul><li>Inicio de sesión y operaciones CRUD.</li><li>Cinco historias y quince escenarios.</li><li>Camino feliz, prueba negativa y límites.</li><li>Reporte HTML y capturas automáticas.</li></ul><p class="rule">A continuación se ejecuta Selenium con el navegador visible.<br>La grabación no contiene voz, para añadir la narración.</p></main></html>'''


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    if not sys.platform.startswith('linux') or not os.environ.get('DISPLAY'):
        raise SystemExit('Esta herramienta de grabación requiere Linux con una pantalla X11. Las pruebas normales funcionan en Windows y macOS con run_tests.py.')
    OUTPUT.mkdir(exist_ok=True)
    started = datetime.now(timezone.utc)
    run_dir = ROOT / 'reports' / started.strftime('%Y%m%dT%H%M%S%fZ')
    run_dir.mkdir(parents=True)
    SeleniumTests.visible = True
    SeleniumTests.pause = 3
    tests = list(unittest.defaultTestLoader.loadTestsFromTestCase(VideoTests))
    tests.sort(key=lambda test: getattr(getattr(test, test._testMethodName), 'scenario')['id'])
    cases = [getattr(getattr(test, test._testMethodName), 'scenario') for test in tests]
    with tempfile.TemporaryDirectory(prefix='selenium-video-') as temporary:
        folder = Path(temporary)
        (folder / 'panel.html').write_text(PANEL, encoding='utf-8')
        (folder / 'intro.html').write_text(INTRO, encoding='utf-8')
        ProgressResult.progress_file = folder / 'progress.json'
        ProgressResult.cases = cases
        ProgressResult.progress_file.write_text(json.dumps(dict(phase='Preparando la ejecución', current=None, cases=cases, results=[])),encoding='utf-8')
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=temporary))
        server.daemon_threads = True
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        base = f'http://127.0.0.1:{server.server_port}'
        window_manager = subprocess.Popen(['openbox'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        panel = viewer = recording = None
        log = (OUTPUT / 'grabacion.log').open('w')
        try:
            panel = browser(1280, 640)
            panel.get(base + '/panel.html')
            viewer = browser(0, 1280)
            viewer.get(base + '/intro.html')
            filename = OUTPUT / 'Tarea4_Selenium_Angel_Urena.mp4'
            recording = subprocess.Popen(['ffmpeg','-y','-loglevel','warning','-f','x11grab',
                '-framerate','20','-video_size','1920x1080','-i',os.environ['DISPLAY']+'.0',
                '-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p',
                '-movflags','+faststart',str(filename)],stdin=subprocess.PIPE,stdout=log,stderr=log,text=True)
            time.sleep(7)  # Tiempo de lectura de la portada del video.
            if recording.poll() is not None:
                raise RuntimeError('FFmpeg no pudo iniciar la grabación. Consultar videos/grabacion.log.')
            class Runner(unittest.TextTestRunner):
                resultclass = ProgressResult
                def _makeResult(self):
                    result = super()._makeResult(); result.run_dir = run_dir
                    return result
            result = Runner(verbosity=2).run(unittest.TestSuite(tests))
            payload = report(result, run_dir, started)
            success = (result.wasSuccessful() and result.testsRun == 15
                       and payload['approved'] == 15 and all(item['screenshot'] for item in payload['scenarios']))
            result.current = None
            result.write_progress('Ejecución terminada' if success else 'Ejecución con fallos')
            viewer.get((run_dir / 'reporte.html').as_uri())
            WebDriverWait(viewer, 10).until(lambda d: len(d.find_elements(By.CSS_SELECTOR, 'article')) == 15)
            viewer.switch_to.window(viewer.current_window_handle)
            viewer.set_window_position(0, 0)
            time.sleep(7)  # Lectura del resultado real de esta ejecución.
            for index in [0, 1, 2]:
                article = viewer.find_elements(By.CSS_SELECTOR, 'article')[index]
                article.find_element(By.TAG_NAME, 'summary').click()
                viewer.execute_script('arguments[0].scrollIntoView({block:"start"})', article)
                time.sleep(5)  # Lectura de las evidencias: feliz, negativa y límites.
            viewer.execute_script('window.scrollTo(0,0)')
            time.sleep(5)
            recording.communicate('q', timeout=30)
            if recording.returncode != 0:
                raise RuntimeError('FFmpeg terminó con error. Consultar videos/grabacion.log.')
            metadata = dict(source_commit=os.environ.get('GITHUB_SHA'),
                            run_id=os.environ.get('GITHUB_RUN_ID'),
                            report=str(run_dir.relative_to(ROOT)), tests=payload['total'],
                            approved=payload['approved'], success=success,
                            environment=payload['environment'], video=filename.name,
                            continuous_recording=True, narration=False)
            (OUTPUT / 'datos_grabacion.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding='utf-8')
            print('MP4 generado:', filename)
            return 0 if success else 1
        finally:
            if recording and recording.poll() is None:
                try: recording.communicate('q', timeout=20)
                except subprocess.TimeoutExpired: recording.kill(); recording.wait()
            for driver in [viewer, panel]:
                if driver:
                    try: driver.quit()
                    except Exception: pass
            server.shutdown(); server.server_close(); thread.join(timeout=5)
            window_manager.terminate(); window_manager.wait(timeout=10)
            log.close()


if __name__ == '__main__':
    raise SystemExit(main())
