# DOC-04 · Arquitectura de software

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.2.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-11 |

Studio se encarga de la ventana de escritorio, la selección de entradas, el progreso y la presentación de la vista previa. WorkForge se encarga de cargar el workspace, interpretar el Markdown, vincular ítems guardados, acceder a GitHub y aplicar las reglas de sincronización de tareas para proyectar el resultado.

El flujo empieza en la ventana, valida las entradas locales, identifica los issues guardados, lee su estado actual y devuelve la comparación a la ventana. Ejecutar las consultas al proveedor fuera del hilo de la interfaz o usar el mecanismo asíncrono de la tecnología elegida. Descartar el resultado si la selección cambió mientras cargaba.

El workspace seleccionado le aporta las credenciales a WorkForge. Mantenerlas fuera del estado de la interfaz, los argumentos de comandos, los registros y los resultados. La vista previa puede leer archivos locales e issues de GitHub. El flujo no invoca la sincronización.

## Tecnología de escritorio y distribución

Usar Python y PySide6 con Qt Widgets. Compilar por separado en CI para macOS, Linux y Windows. Evaluar [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html) para empaquetar. Si Studio usa la CLI, definir cómo encuentra un ejecutable compatible de WorkForge al abrirse desde el escritorio sin el PATH de la terminal.

## Decisiones abiertas

- Versiones mínimas de los sistemas, arquitecturas compatibles y distribución Linux de referencia.
- Integración con WorkForge mediante una API de biblioteca soportada o un comando de CLI con salida estructurada. Antes de elegir, verificar que la interfaz pueda entregar los datos de [DOC-05](05-contratos-de-datos.md) con las mismas reglas que la sincronización.
- Empaquetado y versiones compatibles de WorkForge.
