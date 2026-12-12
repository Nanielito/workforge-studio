# DOC-04 · Software architecture

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.3.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-12 |

Studio owns the desktop window, input selection, progress, and presentation of the preview. WorkForge owns workspace loading, Markdown parsing, matching saved items, GitHub access, and the task synchronization rules used to project the result.

The flow starts in the desktop window, validates local inputs, resolves the saved issues, reads their live state, and returns the comparison to the window. Run provider requests off the UI thread or use the toolkit's asynchronous mechanism. Discard a result if the selection changed while it was loading.

The selected workspace supplies credentials to WorkForge. Keep credentials out of UI state, command arguments, logs, and preview results. The preview path may read local files and GitHub issues. It does not invoke synchronization.

## Desktop stack and distribution

Use Python and PySide6 with Qt Widgets. CI builds a separate development artifact for each initial target.

| Target | Architecture | CI image |
| --- | --- | --- |
| macOS 15 | arm64 (Apple Silicon) | `macos-15` |
| Ubuntu 24.04 LTS (reference Linux distribution) | x86-64 | `ubuntu-24.04` |
| Windows 11 24H2 | x86-64 | `windows-2025` (Windows Server 2025) |

Use [PyInstaller](https://pyinstaller.org/en/stable/usage.html) in one-directory mode to bundle Studio and its Python dependencies on each target CI image. macOS produces an app bundle and the other platforms produce directories with executables. CI archives each bundle to preserve executable permissions and links. These development artifacts do not have production signing or macOS notarization. Linux uses the host's system libraries, including the Qt X11 runtime dependencies.

We evaluated [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html). Its offline dry run with the existing PySide6 environment reported Nuitka as a required missing dependency. PyInstaller provides the required bundles with its prebuilt launcher and avoids a native compiler build in this workflow.

The Windows CI job builds and tests on Windows Server. Launching the packaged application and selecting inputs on the target desktop systems are separate acceptance checks. If Studio uses the CLI for comparison, define how it locates a compatible WorkForge executable without the terminal's PATH.

## Open decisions

- Integration with WorkForge through a supported library API or a structured CLI command. Verify that the chosen interface can return the data in [DOC-05](05-data-contracts.md) using the same rules as synchronization before committing to it.
- Production signing, installers, and supported WorkForge versions for live comparisons.
