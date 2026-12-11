# DOC-03 · Use cases

| Field | Value |
| --- | --- |
| Status | Draft |
| Version | 0.1.0 |
| Product target | WorkForge Studio desktop MVP |
| Last updated | 2026-12-11 |

## UC-01 · Review a GitHub task update

**Preconditions.** The user has a configured GitHub workspace, read access, and a Markdown file whose requirements match saved items.

1. Open Studio, select the workspace and file, and request a preview.
2. Studio resolves each requirement through WorkForge and reads its current GitHub issue.
3. Verify the repository, project, issue number, and issue state. Compare current and projected tasks and check whether the issue body would change.

A completed task can stay complete even if the Markdown lists it as open. A successful preview leaves the issue and local inputs untouched. Covers STUDIO-01 through STUDIO-05.

## UC-02 · Recover from a preview failure

If a workspace or file is invalid, a requirement cannot be matched, or GitHub cannot be read, explain the failure without exposing credentials. The user corrects the selection or access and requests a new preview. Changing the workspace or file clears the previous result so it cannot be mistaken for the new selection. Covers STUDIO-02, STUDIO-03, and STUDIO-05.
