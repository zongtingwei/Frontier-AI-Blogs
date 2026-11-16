---
article_id: 4de95e99f4e8ae1c75d1
source_content_hash: 4d8659de9a42b04ce817b0f76f460195635643b587a38a5185d5253b0a46fd82
source_summary_hash: 83b9f83e9c8da35644118118982b10d1ce011981a575e975b96e9bd06fca64dc
generated_at: '2026-11-16T11:31:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Once you connect to Microsoft, the system automatically identifies
  users in your Microsoft account
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:45+00:00'
  input_hash: 5459fffa9a1ac7cfac29a1f6c2c029c1074622af98ec8c66e6a0630f1b066919
---

# Small organizations can import Microsoft users during initial Workspace setup

The blog introduced a beta feature for very small and small businesses and educational institutions: during initial Workspace setup, connecting a Microsoft business account enables automatic user discovery and one-click import of up to 10 users. Administrators must first verify their domain and activate email records; emails, calendars, contacts, and OneDrive files require a separate migration through the Admin console's data import tool, and an extended rollout began on April 28, 2026, potentially taking more than 15 days.

## Practical use

Helps plan account migration for small organizations by separating user creation from email, calendar, contact, and file migration, and identifying domain and email setup prerequisites.

## Evidence and limitations

This is an administrator-only beta entry point during initial setup, with automatic import limited to 10 users; adding more users requires other methods. The source lists numerous business, enterprise, education, and other editions but provides no tests of migration duration, success rate, or data completeness.

[Source](https://workspaceupdates.googleblog.com/2026/05/small-businesses-can-now-seamlessly-import-users-from-Microsoft-to-Google-Workspace.html)
