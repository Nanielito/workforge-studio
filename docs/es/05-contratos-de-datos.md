# DOC-05 · Contratos de datos

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.1.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-11 |

Estos contratos describen los datos necesarios. La decisión de integración define cómo se representan entre Studio y WorkForge.

| ID | Datos | Información requerida |
| --- | --- | --- |
| DATA-01 | Solicitud de vista previa | Directorio de un workspace existente y archivo Markdown en UTF-8. WorkForge usa la configuración del workspace y el mapa de ítems guardados que corresponde al nombre del archivo elegido. |
| DATA-02 | Comparación de un issue | Repositorio, número del proyecto configurado, número y título del issue, estado abierto o cerrado, lista actual, lista proyectada y si cambiaría el cuerpo del issue. Cada tarea incluye título, estado de completado e identificador cuando esté disponible. |
| DATA-03 | Error de vista previa | Mensaje que identifica el paso que falló e indica cómo corregirlo cuando sea posible. No incluye tokens ni respuestas crudas del proveedor. |

Conservar el orden de las tareas en cada lista. El cuerpo puede cambiar aunque los estados visibles de las tareas sean iguales. Una lectura fallida de un issue no puede mostrarse como una comparación exitosa. Los formatos existentes de configuración y salidas guardadas de WorkForge siguen siendo la referencia.
