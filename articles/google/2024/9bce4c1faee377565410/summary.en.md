---
article_id: 9bce4c1faee377565410
source_content_hash: cb141f4d95c0475e64758fdabcad951ec2ecc978e09ad98d059b1c096f2898bc
source_summary_hash: b85c832443316747a583bf1e713cfd55b46e841c94b7212b52784a26f0a46ae0
generated_at: '2026-11-16T11:39:10+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: expanding data classification labels to now include Gmail
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:11+00:00'
  input_hash: 802e1590a6a170aed0efeb320bff629af3f2808e366cb5ecf4725d131b21209e
---

# Data classification labels open beta for Gmail

Google Workspace expanded data classification labels from Drive to Gmail on the web. Administrators can create or reuse labels, use them as DLP conditions, or apply them automatically; for example, blocking messages labeled “Internal” from external recipients or labeling messages “Confidential” when they contain sensitive financial information.

## Practical use

This supports organization-based email classification, auditing of shared content, and DLP-based blocking or quarantine of sensitive information.

## Evidence and limitations

At the time of the blog, this was an open beta for Gmail on the web, with mobile support planned for later. Gmail DLP rules using classification labels scanned asynchronously, so classification, blocking, or quarantine could occur after a message left the sender’s mailbox and before delivery. Gmail supported only Badged options list and Multiple Options list (Single select) field types.

[Source](https://workspaceupdates.googleblog.com/2024/11/open-beta-data-classification-labels-gmail.html)
