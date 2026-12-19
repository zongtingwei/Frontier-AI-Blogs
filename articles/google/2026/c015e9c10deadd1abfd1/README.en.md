# Google Workspace Expands MCP, CLI, and Agent Approval Controls

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

Google Tasks gains three MCP tools for creating and renaming task lists and moving tasks; existing tools add starring, creation-time ordering, Gmail email attachments, and read-only source links. Google Chat gains five tools for reactions, conversation creation, and membership management. The same actions are available through Workspace CLI, whose command list identifies reads and writes; installation uses npm and requires Node.js 22 or newer. Workspace Studio also provides a read-only third-party MCP approval history and lets users revoke saved Always allow permissions, which continue to expire automatically after 90 days.

## Practical use

Developers can use the new Tasks and Chat actions and apply separate review to reads and writes. Users and administrators can inspect and withdraw third-party agent permissions through the documented Studio controls.

## Evidence and limitations

Existing user review and admin governance still apply. If Workspace Studio is disabled, restricted, or unavailable in an edition, users cannot manage saved MCP permissions through Studio settings. The 90-day expiration still applies, and overall app access can be revoked in Google account connection settings. The announcement stated availability for all Workspace customers and personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2026/12/new-workspace-mcp-and-cli-updates-and-workspace-studio-approval-controls.html)
