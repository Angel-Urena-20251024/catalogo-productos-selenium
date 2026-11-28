# Guía para grabar el video demostrativo

El documento de la tarea no establece una duración máxima. Esta guía propone aproximadamente de cuatro a seis minutos, según lo que tarde la suite. El video debe mostrar una ejecución real y publicarse en YouTube o OneDrive con acceso abierto; Google Drive no está permitido.

## Antes de grabar

Preparar el repositorio, el tablero con las cinco historias y el reporte HTML. Instalar las dependencias y comprobar que todas las pruebas pasan. Cerrar pestañas que muestren información personal. En la terminal, ubicarse en la carpeta del proyecto y ejecutar uno de estos comandos durante la grabación:

Windows:

```powershell
.\.venv\Scripts\python.exe run_tests.py --visible --pausa 2
```

macOS:

```sh
.venv/bin/python run_tests.py --visible --pausa 2
```

La suite muestra Chrome y ejecuta los escenarios sin que tengas que rellenar los formularios. Puedes explicar lo que ocurre mientras se ejecutan. No hace falta memorizar el texto: úsalo como guía y habla a tu ritmo.

## Presentación y tablero

“Hola, soy Ángel Javier Ureña Valenzuela, matrícula 2025-1024. Para esta tarea utilicé mi catálogo de productos y preparé las pruebas con Selenium en Python. El sistema tiene inicio de sesión y permite crear, consultar, editar y eliminar productos.

Aquí están las cinco historias de usuario. Cada una tiene criterios de aceptación y de rechazo. Preparé tres escenarios por historia: uno con datos correctos, otro para comprobar un rechazo y otro para revisar un límite. En total son quince.”

Mostrar las cinco historias y abrir una para que se lean sus criterios. Mostrar la matriz que relaciona las historias con CP01 a CP15.

## Código y ejecución

“Las pruebas están en este archivo. Separé las acciones del formulario en una clase para poder reutilizarlas. Por ejemplo, aquí se escriben los datos y se pulsa Guardar. Después, una aserción comprueba el resultado. Las esperas buscan un cambio concreto en pantalla para que Selenium no avance antes de tiempo.

Voy a ejecutar la suite con el navegador visible. Las pruebas usan una base temporal, así que no van a borrar los productos del uso normal.”

Ejecutar el comando y mostrar la terminal y el navegador. Comentar algunos ejemplos sin narrar cada clic:

“Aquí se comprueba el acceso con credenciales válidas y también el rechazo de una contraseña incorrecta. En el registro de productos se revisan tanto los datos normales como los valores máximos. Esta prueba intenta guardar un precio negativo: lo correcto es que el sistema lo rechace, por eso el escenario puede aprobar.

En la edición comprobamos que un dato inválido no cambie el registro anterior. Y al eliminar, también revisamos la cancelación y qué pasa cuando se borra el último producto.”

## Reporte y cierre

Cuando termine la ejecución, mostrar el resultado real de la terminal. Si hay un fallo, investigarlo antes de grabar la entrega; no presentar un reporte anterior como si perteneciera a esa ejecución.

“Ahora abro el reporte que se acaba de generar. Cada escenario tiene su identificador, el tipo de prueba, el resultado esperado y su estado. Al desplegar esta sección se ve la captura que tomó Selenium automáticamente.

Aquí están también los PNG originales. El proyecto incluye las instrucciones para ejecutarlo en Windows y macOS. En la entrega dejaré el enlace del repositorio, el tablero y este video.”

Abrir al menos una captura de un camino feliz, una negativa y una de límites. Terminar después de mostrar los resultados, sin incluir contraseñas personales ni códigos de acceso de Jira o GitHub.
