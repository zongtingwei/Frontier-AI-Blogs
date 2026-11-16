---
article_id: 431c375138b0a6c282ab
source_content_hash: da59cee3b647210f2cdf3c6098fbbd7722444ac7f0407f248907065ad39bd7df
source_summary_hash: 790d857b976aa01fe8c5d1125cdb95f8942011f8b496daca4571dab995c33c22
generated_at: '2026-11-16T11:39:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can now enable content sharing on personal Workspace accounts
  while preventing data sharing from corporate Workspace accounts on iOS devices
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:38+00:00'
  input_hash: eb4a04fa74c5012fe82f3f0e4dcd165d7c798f7565e8ee07c6138ef3caad890a
---

# Workspace Adds Account-Level iOS Data-Sharing Controls

Admins can now allow content sharing for personal Workspace accounts while blocking data sharing from corporate Workspace accounts on iOS devices. With a managed configuration, admins can also prevent data from unknown sources, typically non-Google Workspace apps, from being shared to personal Workspace accounts across Gmail, Drive, Docs, Sheets, Chat, and more. The setting is managed in the Admin console under iOS Data Sharing, and blocking work-data sending is off by default.

## Practical use

Useful for separating personal and corporate account data flows, restricting work data from reaching personal or unknown apps, and applying controls by organizational unit.

## Evidence and limitations

Actual sharing behavior depends on administrator configuration, and the post does not quantify any reduction in data-exfiltration risk. Availability is limited to the listed Workspace editions and Cloud Identity Premium.

[Source](https://workspaceupdates.googleblog.com/2024/09/additional-ios-data-exfiltration-enhancements.html)
