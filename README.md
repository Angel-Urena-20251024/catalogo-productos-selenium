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
- Python 3.10 o superior.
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
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## Instalación en macOS

Abrir la terminal y ejecutar:

```bash
git clone https://github.com/Angel-Urena-20251024/catalogo-productos-selenium.git
cd catalogo-productos-selenium
python3 -m venv .venv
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

Para consultar el último reporte, abrir `reports/index.html`
desde el navegador después de descargar el proyecto.

## Resultados de las pruebas

Las pruebas también se ejecutaron mediante GitHub Actions
en Windows y macOS.

| Sistema | Pruebas aprobadas | Fallos | Errores | Capturas |
| --- | --- | --- | --- | --- |
| Windows | 15/15 | 0 | 0 | 15 |
| macOS | 15/15 | 0 | 0 | 15 |

Los resultados corresponden al commit `de26a82`.

[Ver ejecución en GitHub Actions](https://github.com/Angel-Urena-20251024/catalogo-productos-selenium/actions/runs/46103621704)

- Reporte de Windows: `reports/windows/reporte.html`
- Reporte de macOS: `reports/macos/reporte.html`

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
