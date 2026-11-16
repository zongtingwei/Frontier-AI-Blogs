---
article_id: 1c3480ff1ea3ffebb8c4
source_content_hash: 8a26361669f8af6fc5d07bcabaabe7dc9a4105915feeaef22b49a8ff4c9df5b8
source_summary_hash: d4b611ee319ee2b933f5ddd95ae909f667ba688f1a539f884b93c5149d82ee45
generated_at: '2026-11-16T11:47:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: only admins with the DLP privilege can see DLP alerts
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:35+00:00'
  input_hash: e8f377d189193e5c97e78edc14ea46ecba1440e71f5ee616239f76b27870cbeb
---

# Control admin-alert visibility by administrator privileges

Google Workspace super administrators can create a custom rule so that only administrators with the DLP privilege can view DLP alerts. Previously, DLP alerts were visible to all administrators; the control limits who can list, update, or delete alerts and reduces irrelevant alerts for other administrators.

## Practical use

Useful for separating security-alert access by responsibility so DLP alerts are exposed only to administrators who need to handle them.

## Evidence and limitations

The blog said the feature was available at that time to all Workspace and legacy G Suite Basic and Business customers, but it provided no configuration example or audit-effect data.

[Source](https://workspaceupdates.googleblog.com/2022/08/admin-role-privileges-for-admin-alerts.html)
