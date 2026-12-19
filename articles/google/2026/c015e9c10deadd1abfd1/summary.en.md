---
article_id: c015e9c10deadd1abfd1
source_content_hash: f92224611599366bf4597902fd126db9763194e9a9d0bb29324cab2accb85e02
source_summary_hash: f02d7b85e16e1da31bf0917fd0b4317f6682ea84fe05850366dd210e7762cb8e
generated_at: '2026-12-19T06:29:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: We’re expanding the actions third-party AI agents can take on a user's
  behalf via Workspace MCP and CLI
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:40+00:00'
  input_hash: 893de6dda3b6819cf0e5ad47119399c2c185d14dfa0e8ffd281ee7b5d2b6730e
---

# Google Workspace Expands MCP, CLI, and Agent Approval Controls

Google Tasks gains three MCP tools for creating and renaming task lists and moving tasks; existing tools add starring, creation-time ordering, Gmail email attachments, and read-only source links. Google Chat gains five tools for reactions, conversation creation, and membership management. The same actions are available through Workspace CLI, whose command list identifies reads and writes; installation uses npm and requires Node.js 22 or newer. Workspace Studio also provides a read-only third-party MCP approval history and lets users revoke saved Always allow permissions, which continue to expire automatically after 90 days.

## Practical use

Developers can use the new Tasks and Chat actions and apply separate review to reads and writes. Users and administrators can inspect and withdraw third-party agent permissions through the documented Studio controls.

## Evidence and limitations

Existing user review and admin governance still apply. If Workspace Studio is disabled, restricted, or unavailable in an edition, users cannot manage saved MCP permissions through Studio settings. The 90-day expiration still applies, and overall app access can be revoked in Google account connection settings. The announcement stated availability for all Workspace customers and personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2026/12/new-workspace-mcp-and-cli-updates-and-workspace-studio-approval-controls.html)
