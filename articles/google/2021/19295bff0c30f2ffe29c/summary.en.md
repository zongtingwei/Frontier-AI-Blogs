---
article_id: 19295bff0c30f2ffe29c
source_content_hash: 63fe93e4eb38f6c0018ee0f9692ff1e35fca338944e0a58b2865b791f4dd2621
source_summary_hash: 0516e6ce3a132616f9f3e2f9ea866b3ae73b4568f5c630fc59dd173964202b9e
generated_at: '2026-11-16T13:12:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The event log and Reports API do not include information about the
  content of notes or attachments
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:12:53+00:00'
  input_hash: 48a59efdd8400fb97e6b07c0d82f70fcb0715961c9c12b72931a9fe3681e427b
---

# Google Keep Adds Audit Logs and an Administration API

The blog introduces audit logs for Google Keep activity and a new API. Audit logs record actions on notes, adding or removing collaborators, and uploading or deleting attachments, and can be included in automated reports through the Reports API; they do not contain note or attachment content. The Keep API, whose rollout was to begin in the following days, lets administrators and authorized apps manage organization-wide access controls.

## Practical use

Administrators can monitor Keep activity, support compliance audits, and automate reporting; developers can manage access controls for enterprise data-protection use cases.

## Evidence and limitations

Logs record that an action occurred but not the content of notes or attachments; the new API had not yet fully rolled out at the time of the blog. These features were for Google Workspace customers and not personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2021/05/keep-audit-logs-and-api.html)
