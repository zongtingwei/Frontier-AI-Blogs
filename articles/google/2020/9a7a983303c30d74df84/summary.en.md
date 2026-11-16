---
article_id: 9a7a983303c30d74df84
source_content_hash: f56a81cfcee901c4db24ef5936fd475638ad9e87b77e87c6ebb4f653baae993f
source_summary_hash: 586e537b0af21d40d8f30c17cbb013aaf2f7a4916a390f8e49719d92eb7e30e0
generated_at: '2026-11-16T13:13:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: any file that is put into a Google Drive trash will be automatically
  deleted after 30 days
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:06+00:00'
  input_hash: 82b73b3a0554c88bcab19827c6eba2ff61ade32d44ad0f53cf43115c7e05954c
---

# Google Drive Trash Items Will Be Automatically Deleted After 30 Days

The blog introduced a policy beginning October 13, 2020, under which files placed in Google Drive Trash would be automatically deleted after 30 days; previously, items remained until users emptied Trash. The rule applied across devices and platforms, and files deleted through Drive File Stream would also be purged from system Trash after 30 days. Admins could still restore items for active users for up to 25 days after deletion. Google Vault retention policies were unaffected unless they became obsolete because they were redundant. Trashed items continued to consume quota.

## Practical use

Admins could update recovery procedures and retention guidance, while users needed to review accidentally deleted files within 30 days.

## Evidence and limitations

This was a 2020 policy announcement. Google Vault policies were not unconditionally unaffected; they could become obsolete if redundant.

[Source](https://workspaceupdates.googleblog.com/2020/09/drive-trash-auto-delete-30-days.html)
