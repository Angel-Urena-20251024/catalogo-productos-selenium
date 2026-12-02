# Catálogo de productos con Selenium

**Estudiante:** Ángel Javier Ureña Valenzuela
**Matrícula:** 2025-1024
**Asignatura:** Programación III
**Tarea 4:** Pruebas automatizadas con Selenium

Para esta tarea utilicé como base el catálogo de productos de
la tarea 3, agregando el inicio de sesión y las pruebas
automatizadas con Selenium en Python.

El sistema permite registrar, consultar, buscar, editar y
eliminar productos. Se realizaron 15 pruebas correspondientes
a cinco historias de usuario.

## Requisitos

- Windows o macOS.
- Python 3.12 para reproducir el entorno verificado; Selenium 4.54.0 (fijado en requirements.txt).
- Git.
- Conexión a internet para instalar las dependencias.

Selenium Manager se encarga de preparar el navegador y su
controlador, por lo que no es necesario instalar ChromeDriver
manualmente.

## Instalación en Windows

Abrir PowerShell y ejecutar:

```powershell
git clone https://github.com/Angel-Urena-20251024/catalogo-productos-selenium.git
cd catalogo-productos-selenium
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## Instalación en macOS

Abrir la terminal y ejecutar:

```bash
git clone https://github.com/Angel-Urena-20251024/catalogo-productos-selenium.git
cd catalogo-productos-selenium
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

## Acceso al sistema

Abrir la siguiente dirección en el navegador:

http://127.0.0.1:8000

Credenciales de prueba:

- Usuario: `admin`
- Contraseña: `Catalogo2026!`

Estas credenciales son únicamente para la demostración.

Una vez dentro del sistema se pueden registrar productos,
buscarlos, modificar sus datos y eliminarlos.

La base de datos SQLite se crea automáticamente de forma local.

Para detener el programa, presionar Control + C en la terminal.

## Ejecutar las pruebas automatizadas

No es necesario iniciar el servidor manualmente para ejecutar
las pruebas, ya que utilizan su propio servidor y una base de
datos temporal.

En Windows:

```powershell
.\.venv\Scripts\python.exe run_tests.py
```

En macOS:

```bash
.venv/bin/python run_tests.py
```

Para visualizar el navegador durante las pruebas, agregar
`--visible --pausa 2` al comando.

Para ejecutar una prueba específica, agregar `--caso CP04`,
por ejemplo.

El resultado esperado es de 15 pruebas aprobadas.

## Historias de usuario

Las historias de usuario se encuentran documentadas en Jira
con sus criterios de aceptación y rechazo.

[Ver tablero de Jira](https://selenium-angel-20251024.atlassian.net/jira/software/projects/KAN/boards/1)

| Historia de usuario | Jira | Casos de prueba |
| --- | --- | --- |
| HU01 - Iniciar y cerrar sesión | [KAN-1](https://selenium-angel-20251024.atlassian.net/browse/KAN-1) | CP01 a CP03 |
| HU02 - Registrar productos | [KAN-2](https://selenium-angel-20251024.atlassian.net/browse/KAN-2) | CP04 a CP06 |
| HU03 - Consultar y buscar productos | [KAN-4](https://selenium-angel-20251024.atlassian.net/browse/KAN-4) | CP07 a CP09 |
| HU04 - Actualizar productos | [KAN-5](https://selenium-angel-20251024.atlassian.net/browse/KAN-5) | CP10 a CP12 |
| HU05 - Eliminar productos | [KAN-6](https://selenium-angel-20251024.atlassian.net/browse/KAN-6) | CP13 a CP15 |

Cada historia cuenta con tres escenarios:

- Camino feliz.
- Prueba negativa.
- Prueba de límites.

El tablero requiere permisos de acceso en Jira.

## Reportes y capturas

Al finalizar las pruebas se genera un reporte HTML con los
resultados y las capturas de pantalla de cada escenario.

Los archivos se guardan en la carpeta `reports/`.

`reports/index.html` es una copia del último reporte generado localmente.
En el commit e07fbff conserva un reporte histórico de macOS; no representa
la ejecución actual de Actions. Cada nueva ejecución local reemplaza ese índice.
Abrir los reportes específicos indicados a continuación para evitar confusiones.

## Resultados de las pruebas

Las pruebas también se ejecutaron mediante GitHub Actions
en Windows y macOS.

| Sistema | Pruebas aprobadas | Fallos | Errores | Capturas |
| --- | --- | --- | --- | --- |
| Windows | 15/15 | 0 | 0 | 15 |
| macOS | 15/15 | 0 | 0 | 15 |

Los resultados de esta tabla corresponden a la ejecución histórica del commit `de26a82` (28 de noviembre de 2026).

[Ver ejecución en GitHub Actions](https://github.com/Angel-Urena-20251024/catalogo-productos-selenium/actions/runs/46103621704)

- Reporte de Windows: `reports/windows/reporte.html`
- Reporte de macOS: `reports/macos/reporte.html`

### Validación en Windows y macOS del código e07fbff

[GitHub Actions: validación del código e07fbff](https://github.com/Angel-Urena-20251024/catalogo-productos-selenium/actions/runs/46804793451)
terminó correctamente en Windows y macOS el 2 de diciembre de 2026 UTC
(1 de diciembre por la noche en República Dominicana).

| Sistema | Ejecución | Aprobados | Fallos / errores / omitidos | Capturas |
| --- | --- | --- | --- | --- |
| Windows | `20261202T034456398558Z` | 15/15 | 0 / 0 / 0 | 15 |
| macOS | `20261202T034449191757Z` | 15/15 | 0 / 0 / 0 | 15 |

- [Reporte actual de Windows](reports/20261202T034456398558Z/reporte.html)
- [Reporte actual de macOS](reports/20261202T034449191757Z/reporte.html)

Cada carpeta conserva `resultados.json` y `capturas/CP01.png` a `CP15.png`.
Los archivos proceden de los ZIP originales de esa ejecución, sin alterar
resultados ni imágenes. Los entornos registrados usan Python 3.12.10 y
Selenium 4.54.0. En GitHub el HTML se ve como código: descargarlo y abrirlo
localmente para ver el reporte. Los artefactos de Actions tienen una retención
configurada de 30 días; conviene conservar estas evidencias en el repositorio.

Las carpetas `reports/windows` y `reports/macos` siguen siendo evidencias
históricas. No se han sustituido y no deben presentarse como la ejecución actual.
Los enlaces históricos se conservan para consultar ejecuciones anteriores.
Las evidencias del código e07fbff y la ejecución visible local se identifican
por sus carpetas y fechas; una ejecución posterior de Actions tendrá otro
identificador y no debe confundirse con ellas.

### Ejecución visible en el Mac del autor

El autor ejecutó la suite real desde Terminal con el navegador visible.
El resultado de `reports/20261202T053712354519Z/resultados.json` registra
15/15 aprobados, sin fallos, errores ni omitidos, con 15 capturas automáticas.
La Terminal informó `Ran 15 tests in 52.220s` y `OK`; la duración entre las
marcas de inicio y fin del JSON es 52.236 s, que incluye la generación del reporte.

- [Reporte de la ejecución visible](reports/20261202T053712354519Z/reporte.html)
- [Resultados y entorno](reports/20261202T053712354519Z/resultados.json)
- [Capturas CP01 a CP15](reports/20261202T053712354519Z/capturas/)

Entorno registrado: Python 3.12.16, Selenium 4.54.0, Chrome 158.0.8127.91,
macOS 27.2.1 ARM64 y modo `visible`. Inicio: 2 de diciembre de 2026,
05:37:12 UTC (01:37:12 en República Dominicana). Esta ejecución local
es distinta de los dos trabajos de Actions anteriores y no es el video de entrega.
Las imágenes incrustadas en el HTML coinciden con los PNG originales.

Para grabar otra ejecución real desde la carpeta del proyecto:

```bash
.venv/bin/python run_tests.py --visible --pausa 2
```

No iniciar `app.py` por separado. La suite prepara su servidor y base temporal.
Cada nueva ejecución conserva su carpeta y actualiza solo el índice local.

También se incluyen dos pruebas adicionales relacionadas
con el almacenamiento en SQLite.

## Estructura del proyecto

| Archivo o carpeta | Descripción |
| --- | --- |
| `app.py` | Archivo principal del programa |
| `feature_*.py` | Operaciones CRUD |
| `static/` | Interfaz del sistema |
| `tests/` | Pruebas automatizadas |
| `docs/` | Documentación de las pruebas |
| `reports/` | Reportes HTML y capturas |
| `run_tests.py` | Ejecución de las pruebas |
| `requirements.txt` | Dependencias del proyecto |
| `.github/workflows/` | Configuración de GitHub Actions |
