# DOC-03 · Casos de uso

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.1.0 |
| Producto objetivo | MVP de escritorio de WorkForge Studio |
| Última actualización | 2026-12-11 |

## UC-01 · Revisar una actualización de tareas en GitHub

**Precondiciones.** El usuario tiene un workspace de GitHub configurado, acceso de lectura y un Markdown cuyos requisitos coinciden con ítems guardados.

1. Abrir Studio, elegir el workspace y el archivo, y pedir una vista previa.
2. Studio resuelve cada requisito mediante WorkForge y lee su issue actual en GitHub.
3. Verificar el repositorio, el proyecto, el número y el estado del issue. Comparar las tareas actuales y proyectadas y comprobar si cambiaría el cuerpo del issue.

Una tarea completa puede seguir completa aunque el Markdown la liste como abierta. Una vista previa exitosa deja intactos el issue y las entradas locales. Cubre STUDIO-01 a STUDIO-05.

## UC-02 · Recuperarse de un error en la vista previa

Si un workspace o archivo no es válido, no se encuentra una coincidencia para un requisito o falla la lectura de GitHub, explicar el error sin exponer credenciales. El usuario corrige la selección o el acceso y vuelve a pedir la vista previa. Cambiar el workspace o el archivo limpia el resultado anterior para evitar que se confunda con el de la nueva selección. Cubre STUDIO-02, STUDIO-03 y STUDIO-05.
