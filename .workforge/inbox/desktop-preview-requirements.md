# WorkForge Studio desktop preview

## Open the desktop preview and select its inputs

ID: studio-desktop-inputs
Source: studio-spec
Namespace: workforge-studio/desktop-preview
Technical reference: docs/en/01-vision-and-scope.md (First milestone)
Technical reference: docs/en/02-software-requirements-specification.md (STUDIO-01, STUDIO-02, STUDIO-06)
Technical reference: docs/en/03-use-cases.md (UC-01, UC-02)
Technical reference: docs/en/04-software-architecture.md (Input selection and desktop distribution)
Technical reference: docs/en/05-data-contracts.md (DATA-01)
Technical reference: docs/en/06-quality-and-governance.md (QA-01, QA-05)

Provide a desktop entry point and let the user select an existing GitHub workspace and a Markdown file.

- [id: open-window] Open a Python and PySide6 Qt Widgets window on macOS, Linux, and Windows without a local web server or browser
- [id: select-inputs] Select an existing GitHub workspace and UTF-8 Markdown file and explain invalid selections
- [id: package-desktop] Define supported OS versions and architectures and the reference Linux distribution, evaluate pyside6-deploy, and build a package per system in CI
- [id: verify-desktop-inputs] Verify launching from the desktop and selecting a workspace and Markdown file from paths with spaces and non-ASCII characters on macOS, Linux, and Windows

## Resolve the saved issue and read its current tasks

ID: studio-github-current
Depends_on: studio-desktop-inputs
Source: studio-spec
Namespace: workforge-studio/desktop-preview
Technical reference: docs/en/02-software-requirements-specification.md (STUDIO-02, STUDIO-03)
Technical reference: docs/en/03-use-cases.md (UC-01, UC-02)
Technical reference: docs/en/04-software-architecture.md (WorkForge integration, provider access, and desktop distribution)
Technical reference: docs/en/05-data-contracts.md (DATA-01, DATA-02, DATA-03)
Technical reference: docs/en/06-quality-and-governance.md (QA-03, QA-05)

Use WorkForge's saved item references and matching rules to find each issue. Read GitHub without blocking the desktop window.

- [id: verify-integration-contract] Evaluate a supported WorkForge library API or structured CLI command and verify that the chosen interface provides DATA-01 through DATA-03 using WorkForge's synchronization rules
- [id: locate-workforge] If using the CLI, define how the packaged Studio app finds a compatible WorkForge executable without the terminal's PATH
- [id: resolve-issue] Use the saved item map for the selected filename and WorkForge's matching rules to resolve each requirement and explain unresolved matches
- [id: show-current] Read issues asynchronously and show the repository, configured project number, issue number, title and state, and the current task list
- [id: handle-read-errors] Test that a failed GitHub read identifies the failed step and offers a next action when known, without showing a successful comparison, credentials or raw provider responses

## Compare current and projected GitHub tasks without writing

ID: studio-github-projection
Depends_on: studio-github-current
Source: studio-spec
Namespace: workforge-studio/desktop-preview
Technical reference: docs/en/02-software-requirements-specification.md (STUDIO-04, STUDIO-05, STUDIO-06, Reference scenario)
Technical reference: docs/en/03-use-cases.md (UC-01, UC-02)
Technical reference: docs/en/04-software-architecture.md (Read-only preview and stale results)
Technical reference: docs/en/05-data-contracts.md (DATA-02)
Technical reference: docs/en/06-quality-and-governance.md (QA-02, QA-03, QA-04, QA-05)

Use WorkForge's synchronization rules to project the result through a read-only preview.

- [id: compare-tasks] Show current and projected tasks side by side in their original list order, with titles, completion states and available identifiers, and report whether the issue body would change
- [id: clear-stale-preview] Clear the previous preview when either input changes and discard any result still loading for the previous selection
- [id: preserve-state] Verify that preview sends no provider mutations and leaves the source Markdown, workspace configuration and saved output untouched
- [id: verify-projected-change] Use a fixture where a task change produces a different issue body and verify both the projected task list and the change indicator
- [id: reproduce-issue-63] Reproduce the issue #63 scenario with test data and verify that all six completed tasks stay complete and the issue body stays identical
- [id: verify-packaged-preview] Launch the packaged app from the desktop on macOS, Linux, and Windows and rerun the issue #63 fixture, verifying WorkForge CLI discovery without the terminal's PATH when applicable
