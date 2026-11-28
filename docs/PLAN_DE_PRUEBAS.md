# Plan de pruebas del catálogo

Autor: Ángel Javier Ureña Valenzuela · Matrícula 2025-1024 · Programación III

El alcance incluye autenticación y operaciones CRUD sobre productos. Se ejecutan 15 escenarios: camino feliz, prueba negativa y prueba de límites para cada una de las cinco historias. La matriz CSV relaciona cada caso con su historia y método de Selenium.

## Entorno y datos

Se requiere Python 3.10 o posterior y Selenium. Selenium Manager prepara Chrome for Testing y su controlador para el sistema operativo. El repositorio incluye una ejecución automática independiente en Windows y macOS mediante GitHub Actions.

La suite levanta su propio servidor en un puerto local disponible y crea una base SQLite temporal. Abre un navegador nuevo en cada escenario, limpia los registros y las sesiones y elimina la base temporal al terminar. No modifica catalogo.db del uso manual. La preparación de registros se hace en SQLite; las acciones evaluadas y las comprobaciones de interfaz se realizan con Selenium WebDriver.

Se utilizan WebDriverWait y condiciones visibles para esperar las respuestas. La pausa opcional de la grabación solo permite leer la pantalla al terminar un escenario; no sustituye las esperas de Selenium.

## Reglas y límites

- Usuario: de 5 a 30 caracteres. Contraseña: de 8 a 64.
- Nombre de producto: de 1 a 100 caracteres, sin espacios exteriores.
- Precio: de 0 a 9999999, con un máximo de dos decimales.
- Existencias: enteros de 0 a 1000000.
- Búsqueda: hasta 100 caracteres. No distingue mayúsculas, pero conserva tildes.
- Eliminación: requiere confirmación y debe manejar el paso de un registro a cero.

## Evidencias y criterio de aprobación

Cada escenario contiene aserciones sobre el resultado visible. Las verificaciones de SQLite complementan esas aserciones y comprueban que una operación inválida no cambió datos. La cancelación es la prueba negativa de eliminación: la operación solicitada se rechaza y el registro se conserva.

El ejecutor genera un HTML con estado, resultado esperado, duración, entorno y captura automática de cada escenario. El mismo directorio contiene resultados.json y los PNG originales. También se conserva el último reporte en reports/index.html con las imágenes incrustadas, para poder abrirlo sin archivos externos.

La suite solo termina con código cero si se ejecutaron pruebas, no hubo fallos, errores ni omisiones y existe un resultado por caso. Un fallo se registra como tal; el reporte no convierte escenarios negativos en fallos si la aplicación rechaza correctamente el dato inválido.

## Límites del alcance

Estas son pruebas funcionales de una aplicación académica local. No constituyen pruebas de carga, auditoría de seguridad ni certificación para publicar el servidor en Internet. Los 15 escenarios comprueban ejemplos representativos; no agotan todas las combinaciones de datos inválidos.

## Fuentes técnicas

- Selenium WebDriver, esperas: https://www.selenium.dev/documentation/webdriver/waits/
- Selenium Manager: https://www.selenium.dev/documentation/selenium_manager/
- Selenium, capturas de pantalla: https://www.selenium.dev/documentation/webdriver/interactions/windows/#take-screenshot
- Python, unittest: https://docs.python.org/3/library/unittest.html
- Python, sqlite3: https://docs.python.org/3/library/sqlite3.html

Las historias deben publicarse en Jira o Azure DevOps. Los archivos de preparación incluidos aquí no sustituyen el tablero exigido por el profesor.
