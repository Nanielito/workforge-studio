# DOC-06 · Calidad y gobernanza

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.2.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-11 |

## Verificación

| ID | Comprobación |
| --- | --- |
| QA-01 | Abrir la ventana y elegir un workspace y un Markdown sin navegador ni servidor local. Cubre STUDIO-01 y STUDIO-02. |
| QA-02 | Usar datos de prueba del issue #63 con seis tareas completas y sus equivalentes abiertas en Markdown. Verificar que las seis sigan completas en la proyección y que el cuerpo quede igual. Cubre STUDIO-03 y STUDIO-04. |
| QA-03 | Cambiar una tarea en los datos de prueba para que el cuerpo proyectado sea distinto. Verificar la lista proyectada y el indicador de cambios. Simular una falla de lectura y verificar que el usuario vea un error seguro. Cubre STUDIO-03 y STUDIO-04. |
| QA-04 | Comprobar que la vista previa no envía escrituras al proveedor y deja intactos el Markdown, la configuración del workspace y las salidas guardadas. Cubre STUDIO-05. |
| QA-05 | Generar un paquete por sistema en CI. En cada entorno compatible de macOS, Linux y Windows, abrir la app empaquetada desde el escritorio, seleccionar entradas con espacios y caracteres no ASCII en sus rutas y reproducir la comparación del issue #63 con datos de prueba. Si corresponde, verificar que Studio encuentre la CLI sin el PATH de la terminal. Cubre STUDIO-06. |

Usar datos de prueba para las comprobaciones automatizadas. Se pueden complementar con una comprobación de solo lectura contra GitHub.

## De la especificación a los ítems de WorkForge

Mantener sincronizados el inglés y el español y conservar los identificadores. Vincular cada ítem propuesto del inbox del workspace con sus criterios de aceptación y los casos de uso o contratos de datos pertinentes. Definir dependencias según el trabajo que deba completarse primero. Previsualizar el borrador contra el workspace de destino antes de publicar. Registrar las decisiones de arquitectura abiertas antes de tratarlas como restricciones de implementación.
