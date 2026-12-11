# DOC-06 · Quality and governance

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.2.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-11 |

## Verification

| ID | Check |
| --- | --- |
| QA-01 | Open the desktop window and select a workspace and Markdown file without a browser or local server. Covers STUDIO-01 and STUDIO-02. |
| QA-02 | Use a GitHub fixture for issue #63 with six completed tasks and matching open tasks in Markdown. Verify that the projection keeps all six complete and reports no body change. Covers STUDIO-03 and STUDIO-04. |
| QA-03 | Change a task in the fixture so the projected body differs. Verify the projected list and change indicator. Simulate a read failure and verify that the user sees a safe error. Covers STUDIO-03 and STUDIO-04. |
| QA-04 | Assert that preview sends no provider mutations and leaves the Markdown, workspace configuration, and saved output intact. Covers STUDIO-05. |
| QA-05 | Build a package per system in CI. On every supported macOS, Linux, and Windows target, open the package from the desktop, select inputs whose paths contain spaces and non-ASCII characters, and reproduce the issue #63 comparison with test data. Verify CLI discovery without the terminal's PATH when applicable. Covers STUDIO-06. |

Use fixture data for automated checks. A live read-only smoke check may supplement them.

## From specification to WorkForge items

Keep English and Spanish in sync and keep IDs stable. Link each proposed WorkForge item in the workspace inbox to its acceptance criteria and any relevant use case or data contract. Base dependencies on work that must land first. Preview the draft against the intended workspace before publishing. Record open architecture decisions before treating them as implementation constraints.
