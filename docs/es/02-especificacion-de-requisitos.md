# DOC-02 · Especificación de requisitos

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.2.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-11 |

Criterios de aceptación preliminares para la vista previa de escritorio.

| ID | Criterio de aceptación |
| --- | --- |
| STUDIO-01 | El usuario abre una ventana de escritorio sin levantar un servidor web local ni usar un navegador. |
| STUDIO-02 | El usuario elige un workspace existente de GitHub y un Markdown. Studio vincula los requisitos con los ítems guardados usando las reglas de WorkForge y explica qué coincidencias quedaron sin resolver. |
| STUDIO-03 | La vista previa identifica el repositorio y el proyecto configurados, el número y el estado abierto o cerrado del issue, y el estado actual de cada tarea. Si falla la lectura, muestra el error sin exponer credenciales. |
| STUDIO-04 | La vista previa muestra lado a lado las tareas actuales y proyectadas e indica si cambiaría el cuerpo del issue. La proyección usa las reglas de sincronización de WorkForge. |
| STUDIO-05 | Generar una vista previa deja intactos el Markdown original, la salida del workspace y el issue de GitHub. |
| STUDIO-06 | La app empaquetada se abre desde el escritorio en cada entorno compatible de macOS, Linux y Windows y previsualiza entradas con espacios y caracteres no ASCII en sus rutas. Si Studio usa la CLI, encuentra un ejecutable compatible de WorkForge sin depender del PATH de la terminal. |

## Caso de referencia

En la prueba del prototipo web, el issue #63 estaba cerrado con seis tareas completas. El Markdown de origen listaba las seis como abiertas. La proyección conservó las seis como completas e indicó que el cuerpo del issue quedaría igual. Usá datos de prueba para reproducir ese estado y verificar la app de escritorio sin depender del issue real.
