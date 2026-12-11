# DOC-01 · Visión y alcance

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.2.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-11 |

WorkForge Studio ofrece una ventana de escritorio para revisar las actualizaciones de tareas. El prototipo web local demostró este flujo con el workspace de GitHub Projects de WorkForge. Studio es un proyecto aparte y toma ese flujo de revisión como primer hito.

## Primer hito

Abrir un workspace existente de WorkForge, elegir un Markdown vinculado a un issue existente de GitHub y revisar lado a lado las listas actual y proyectada de tareas. La ventana muestra el repositorio, el proyecto y el issue para que se pueda verificar el destino. El flujo funciona sin servidor web local ni navegador.

Este borrador abarca vistas previas de solo lectura para workspaces de GitHub. La creación de ítems, la aplicación de actualizaciones, la configuración de proveedores y el soporte para Jira y Trello quedan fuera del primer hito.

## Integración

WorkForge se encarga de interpretar el Markdown, leer la configuración del workspace, identificar el issue y aplicar las reglas de sincronización de tareas. Studio usa esas reglas para calcular la proyección. Studio usa Python y PySide6 con Qt Widgets para macOS, Linux y Windows desde el primer hito. La interfaz de integración queda por definir.
