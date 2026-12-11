# DOC-04 · Software architecture

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.2.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-11 |

Studio owns the desktop window, input selection, progress, and presentation of the preview. WorkForge owns workspace loading, Markdown parsing, matching saved items, GitHub access, and the task synchronization rules used to project the result.

The flow starts in the desktop window, validates local inputs, resolves the saved issues, reads their live state, and returns the comparison to the window. Run provider requests off the UI thread or use the toolkit's asynchronous mechanism. Discard a result if the selection changed while it was loading.

The selected workspace supplies credentials to WorkForge. Keep credentials out of UI state, command arguments, logs, and preview results. The preview path may read local files and GitHub issues. It does not invoke synchronization.

## Desktop stack and distribution

Use Python and PySide6 with Qt Widgets. Build separately in CI for macOS, Linux, and Windows. Evaluate [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html) for packaging. If Studio uses the CLI, define how the packaged app finds a compatible WorkForge executable when launched from the desktop without the terminal's PATH.

## Open decisions

- Minimum OS versions, supported architectures, and the reference Linux distribution.
- Integration with WorkForge through a supported library API or a structured CLI command. Verify that the chosen interface can return the data in [DOC-05](05-data-contracts.md) using the same rules as synchronization before committing to it.
- Packaging and compatible WorkForge versions.
