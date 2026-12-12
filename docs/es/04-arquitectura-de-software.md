# DOC-04 · Arquitectura de software

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.3.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-12 |

Studio se encarga de la ventana de escritorio, la selección de entradas, el progreso y la presentación de la vista previa. WorkForge se encarga de cargar el workspace, interpretar el Markdown, vincular ítems guardados, acceder a GitHub y aplicar las reglas de sincronización de tareas para proyectar el resultado.

El flujo empieza en la ventana, valida las entradas locales, identifica los issues guardados, lee su estado actual y devuelve la comparación a la ventana. Ejecutar las consultas al proveedor fuera del hilo de la interfaz o usar el mecanismo asíncrono de la tecnología elegida. Descartar el resultado si la selección cambió mientras cargaba.

El workspace seleccionado le aporta las credenciales a WorkForge. Mantenerlas fuera del estado de la interfaz, los argumentos de comandos, los registros y los resultados. La vista previa puede leer archivos locales e issues de GitHub. El flujo no invoca la sincronización.

## Tecnología de escritorio y distribución

Usar Python y PySide6 con Qt Widgets. CI genera un artefacto de desarrollo por cada entorno inicial.

| Entorno | Arquitectura | Imagen de CI |
| --- | --- | --- |
| macOS 15 | arm64 (Apple Silicon) | `macos-15` |
| Ubuntu 24.04 LTS (distribución Linux de referencia) | x86-64 | `ubuntu-24.04` |
| Windows 11 24H2 | x86-64 | `windows-2025` (Windows Server 2025) |

Usar [PyInstaller](https://pyinstaller.org/en/stable/usage.html) en modo de directorio para empaquetar Studio y sus dependencias de Python en cada imagen de CI. macOS genera un paquete de aplicación y los otros sistemas generan directorios con ejecutables. CI archiva cada paquete para conservar los permisos de ejecución y los enlaces. Estos artefactos de desarrollo carecen de firma de producción y notarización de macOS. Linux usa las bibliotecas del sistema anfitrión, incluidas las dependencias de Qt para X11.

Evaluamos [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html). La simulación sin instalación, con el entorno existente de PySide6, indicó que faltaba Nuitka. PyInstaller genera los paquetes requeridos con su lanzador precompilado y evita compilar código nativo en este flujo.

El job de Windows compila y prueba en Windows Server. Abrir la aplicación empaquetada y seleccionar entradas en los escritorios de destino son comprobaciones de aceptación separadas. Si Studio usa la CLI para comparar, hay que definir cómo encuentra un ejecutable compatible de WorkForge sin el PATH de la terminal.

## Decisiones abiertas

- Integración con WorkForge mediante una API de biblioteca soportada o un comando de CLI con salida estructurada. Antes de elegir, verificar que la interfaz pueda entregar los datos de [DOC-05](05-contratos-de-datos.md) con las mismas reglas que la sincronización.
- Firma de producción, instaladores y versiones compatibles de WorkForge para comparaciones en vivo.
