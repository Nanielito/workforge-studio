# DOC-01 · Vision and scope

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.2.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-11 |

WorkForge Studio gives WorkForge users a desktop window for reviewing task updates. The local web prototype demonstrated this workflow with WorkForge's GitHub Projects workspace. Studio is a separate project, with the same review workflow as its first milestone.

## First milestone

Open an existing WorkForge workspace, select a Markdown file linked to an existing GitHub issue, and review the current and projected task lists side by side. Show the repository, project and issue so users can verify the destination. The workflow runs without a local web server or browser.

This draft covers read-only previews for GitHub workspaces. Creating items, applying updates, configuring providers, and supporting Jira and Trello are outside the first milestone.

## Integration

WorkForge owns Markdown parsing, workspace configuration, issue matching, and task synchronization rules. Studio uses those rules for the projection. Studio uses Python and PySide6 with Qt Widgets for macOS, Linux, and Windows from the first milestone. The integration interface remains open.
