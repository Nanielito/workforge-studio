# WorkForge Studio agent guide

## Project scope

- Studio is a separate desktop companion to WorkForge. The first milestone uses Python and PySide6 with Qt Widgets and targets macOS, Linux, and Windows.
- The MVP previews GitHub task updates in an existing workspace. It shows the current and projected task lists and whether the issue body would change. Preview is read-only and requires no local web server.
- Studio owns the desktop workflow. Reuse WorkForge for workspace configuration, Markdown parsing, saved issue matching, and task synchronization rules. The choice between a supported library API and a structured CLI command is open.

## Where to work

- [Technical documentation](docs/README.md) is the baseline for scope, requirements, use cases, architecture, data contracts, and verification. English is canonical, and Spanish is updated in the same change.
- [WorkForge inbox](.workforge/inbox/) holds planning drafts. Preview the exact draft against the configured workspace before publication. Publish or modify remote items only when explicitly authorized.
- Keep credentials in the ignored workspace `.env`. Keep credentials and raw provider responses out of previews, logs, fixtures, and commits.

## Development

Install with `python -m pip install -e ".[dev]"` in an active virtual environment.
Launch with `workforge-studio` and run `python -m pytest` for the desktop smoke test.
CI runs the same test and builds a PyInstaller artifact on each target in [DOC-04](docs/en/04-software-architecture.md).

## Keep in sync

- When a change materially affects scope, architecture, integration, supported platforms, or the development and verification workflow, update the relevant parts of this guide in the same change.
- Update affected English and Spanish documents together. Preserve stable IDs and update document version and date headers and the baseline index as appropriate.
- If an approved scope or acceptance criterion changes, review the corresponding inbox draft or tracked item. Keep its references and tasks aligned with the documentation. External updates still require explicit authorization.
- Keep this guide short. Put detailed decisions, contracts, and verification procedures in the technical documentation and link to them here when needed.
