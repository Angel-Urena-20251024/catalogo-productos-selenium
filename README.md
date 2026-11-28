# Catálogo de productos con pruebas Selenium

Proyecto individual de **Ángel Javier Ureña Valenzuela · 2025-1024**, para la tarea 4 de Programación III. Parte del catálogo desarrollado para la tarea 3 y añade autenticación y pruebas de navegador. Esta copia se mantiene en un repositorio independiente.

La aplicación permite iniciar sesión, registrar, consultar, buscar, actualizar y eliminar productos. La suite contiene **15 escenarios**, organizados en cinco historias con camino feliz, prueba negativa y prueba de límites. Utiliza Selenium WebDriver en Python; no utiliza Selenium IDE.

## Requisitos

- Windows o macOS.
- Python **3.10 o posterior**; la automatización de GitHub usa Python 3.12.
- Git para clonar el repositorio, o descargar el código desde GitHub para probarlo localmente.
- Internet para instalar Selenium y descargar el navegador y su controlador la primera vez.

Selenium Manager prepara una versión estable de Chrome for Testing. No hace falta instalar manualmente ChromeDriver. Se puede reutilizar una instalación indicando las variables opcionales `CHROME_BINARY` y `CHROMEDRIVER`.

## Windows

Abrir PowerShell y ejecutar una línea a la vez:

```powershell
git clone https://github.com/Angel-Urena-20251024/catalogo-productos-selenium.git
cd catalogo-productos-selenium
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## macOS

Abrir Terminal y ejecutar una línea a la vez:

```sh
git clone https://github.com/Angel-Urena-20251024/catalogo-productos-selenium.git
cd catalogo-productos-selenium
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

## Probar la aplicación manualmente

Con el servidor en ejecución, abrir **http://127.0.0.1:8000** en esa misma computadora.

- Usuario de demostración: **admin**.
- Contraseña de demostración: **Catalogo2026!**.

Registrar un cuaderno con precio 150.25 y diez unidades. Buscarlo, editar sus existencias, cancelar una eliminación y luego confirmarla. Cerrar sesión debe devolver al formulario de acceso. Para detener el servidor, presionar **Control + C** en la terminal.

`catalogo.db` se crea localmente y está excluido de Git. Esas credenciales pertenecen exclusivamente a esta demostración. Las variables `CATALOGO_USER` y `CATALOGO_PASSWORD` permiten cambiarlas; deben respetar los intervalos indicados en el login. El servidor escucha únicamente en la propia computadora y no está pensado como despliegue público.

## Ejecutar todas las pruebas

No hace falta iniciar `app.py`: la suite prepara un servidor y una base temporal propios.

**Windows:**

```powershell
.\.venv\Scripts\python.exe run_tests.py
```

**macOS:**

```sh
.venv/bin/python run_tests.py
```

Para mostrar el navegador durante el video, añadir `--visible --pausa 2`. Para ejecutar solo un caso, añadir por ejemplo `--caso CP04`.

El resultado esperado es **15 pruebas aprobadas**, sin errores ni omisiones. Una prueba negativa aprueba cuando la aplicación rechaza correctamente el dato o la operación inválida.

## Reportes y capturas

- `reports/index.html`: último reporte; se abre directamente en el navegador y contiene las capturas incrustadas.
- `reports/<identificador-de-ejecución>/reporte.html`: reporte de una ejecución concreta.
- `reports/<identificador-de-ejecución>/capturas/`: PNG automático de cada escenario.
- `reports/<identificador-de-ejecución>/resultados.json`: resultados y datos del entorno.

GitHub muestra el código de los HTML. Para visualizarlos localmente, descargar el archivo o clonar el repositorio y abrirlo con el navegador. En la pestaña **Actions** también se pueden consultar las ejecuciones en Windows y macOS y sus artefactos.

## Validación en Windows y macOS

La [ejecución verificada de GitHub Actions](https://github.com/Angel-Urena-20251024/catalogo-productos-selenium/actions/runs/46103621704) corresponde al código `de26a82`:

| Sistema | Escenarios Selenium | Fallos | Errores | Capturas |
| --- | --- | --- | --- | --- |
| Windows | 15 de 15 aprobados | 0 | 0 | 15 |
| macOS | 15 de 15 aprobados | 0 | 0 | 15 |

Los reportes originales están en `reports/windows/reporte.html` y `reports/macos/reporte.html`, junto con sus PNG y `resultados.json`. `reports/index.html` conserva una copia del reporte de macOS. Al ejecutar la suite de nuevo, ese índice pasa a mostrar la nueva ejecución; las evidencias verificadas de cada sistema se mantienen en sus carpetas.

También hay dos pruebas de regresión de almacenamiento en `tests/test_storage.py`. Comprueban el cierre de SQLite y la reversión de una transacción fallida. Se ejecutan con el Python del entorno virtual y `-m unittest -v tests.test_storage`.

## Organización

| Ubicación | Contenido |
| --- | --- |
| `app.py`, `feature_*.py` | Servidor, autenticación, validación y operaciones CRUD |
| `static/` | Formularios, estilos y comportamiento de la interfaz |
| `tests/pages.py` | Interacciones de Selenium y esperas explícitas |
| `tests/test_selenium.py` | Los 15 escenarios y sus aserciones |
| `run_tests.py` | Ejecución, capturas y generación del HTML |
| `docs/matriz_pruebas.csv` | Relación entre historias, escenarios y métodos |
| `docs/PLAN_DE_PRUEBAS.md` | Alcance, reglas, entorno y criterio de aprobación |
| `docs/historias_para_jira.csv` | Preparación para publicar las cinco historias en Jira |
| `.github/workflows/selenium.yml` | Ejecución automática en Windows y macOS |

## Historias publicadas en Jira

[Tablero individual de la tarea 4](https://selenium-angel-20251024.atlassian.net/jira/software/projects/KAN/boards/1).

| Historia | Jira | Escenarios |
| --- | --- | --- |
| HU01 · Iniciar y cerrar sesión | [KAN-1](https://selenium-angel-20251024.atlassian.net/browse/KAN-1) | CP01 a CP03 |
| HU02 · Registrar productos | [KAN-2](https://selenium-angel-20251024.atlassian.net/browse/KAN-2) | CP04 a CP06 |
| HU03 · Consultar y buscar productos | [KAN-4](https://selenium-angel-20251024.atlassian.net/browse/KAN-4) | CP07 a CP09 |
| HU04 · Actualizar productos | [KAN-5](https://selenium-angel-20251024.atlassian.net/browse/KAN-5) | CP10 a CP12 |
| HU05 · Eliminar productos con confirmación | [KAN-6](https://selenium-angel-20251024.atlassian.net/browse/KAN-6) | CP13 a CP15 |

Cada historia contiene criterios de aceptación y rechazo, escenarios con resultados esperados y enlaces al código, matriz, plan, reportes y capturas. El tablero requiere acceso al sitio de Jira; todavía no se han enviado invitaciones al profesor ni al monitor por indicación del autor.

## Entrega académica

El profesor exige **tres enlaces en Texto en línea**: repositorio de GitHub, tablero de Jira o Azure DevOps y video público en YouTube o OneDrive. Las historias deben estar publicadas en el tablero con criterios de aceptación y rechazo. El CSV y los documentos locales de preparación no sustituyen ese requisito. No se entregan ZIP ni historias en PDF, Word o README como sustituto del tablero.

El video debe mostrar una ejecución real de las pruebas y sus resultados. Consultar `docs/GUIA_VIDEO.md`. Antes del cierre, comprobar el acceso al código, al tablero y al video desde una sesión sin permisos de edición. No modificar los entregables después de la fecha límite.
