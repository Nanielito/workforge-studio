# DOC-02 · Software requirements

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.2.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-11 |

Draft acceptance criteria for the desktop preview.

| ID | Acceptance criterion |
| --- | --- |
| STUDIO-01 | The user opens a desktop window without starting a local web server or using a browser. |
| STUDIO-02 | The user selects an existing GitHub workspace and a Markdown file. Studio matches requirements to saved items using WorkForge's rules and explains unresolved matches. |
| STUDIO-03 | The preview identifies the configured repository and project, the issue number and open or closed state, and each task's current completion state. Read failures are reported without exposing credentials. |
| STUDIO-04 | The preview shows current and projected tasks side by side and reports whether the issue body would change. The projection uses WorkForge's synchronization rules. |
| STUDIO-05 | Generating a preview leaves the source Markdown, workspace output and GitHub issue untouched. |
| STUDIO-06 | The packaged app opens from the desktop on every supported macOS, Linux, and Windows target and previews inputs from paths containing spaces and non-ASCII characters. If Studio uses the CLI, it locates a compatible WorkForge executable without relying on the terminal's PATH. |

## Reference scenario

In the web prototype test, issue #63 was closed with six completed tasks. The source Markdown listed all six as open. The projection kept all six complete and indicated that the issue body would stay the same. Reproduce that state with test data so the desktop acceptance check is independent of the live issue.
