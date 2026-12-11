# DOC-05 · Data contracts

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.1.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-11 |

These are logical contracts. The integration decision defines how they are represented across the Studio and WorkForge boundary.

| ID | Data | Required information |
| --- | --- | --- |
| DATA-01 | Preview request | Existing workspace directory and UTF-8 Markdown file. WorkForge uses the workspace configuration and the saved item map for the selected filename. |
| DATA-02 | Issue comparison | Repository, configured project number, issue number and title, open or closed state, current task list, projected task list, and whether the issue body would change. Each task carries its title, completion state, and an identifier when available. |
| DATA-03 | Preview failure | A message that identifies the failed step and gives the user an action when available. Never include tokens or raw provider responses. |

Keep task order within each list. A body change may occur even when the visible task states are the same. A failed issue read cannot be shown as a successful comparison. WorkForge's existing workspace and saved output formats remain authoritative.
