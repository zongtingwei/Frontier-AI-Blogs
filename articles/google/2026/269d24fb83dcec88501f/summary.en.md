---
article_id: 269d24fb83dcec88501f
source_content_hash: 5f50d053e5bf17c818cd882f2493a671012818ad1d8f9aab839a48c03539228c
source_summary_hash: 66f8abec213a1a03709f0b9b505f5d758c80cbe1b21fd85aa2563f0538ca360b
generated_at: '2026-11-16T11:31:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Comment email notifications now include badges for external documents
  and users
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:45+00:00'
  input_hash: 6c2aa898141e84357efb7e8a04815b28dc85cb80193f9edc4f67541f275a55ca
---

# Workspace expands warning badges for external files and users

The blog described expanded coverage for out-of-domain file warnings first introduced in April 2025, adding the Android and iOS apps for Drive, Docs, Sheets, and Slides, as well as comment and file-sharing notification emails. External badges would also be triggered when documents were accessible to Chat spaces or Google Groups configured to allow external users, or to service accounts owned by an external Google Cloud organization. The announcement reported that the update was available at the time to all Workspace customers and enabled by default.

## Practical use

The badges help users identify external participants and sharing relationships across mobile apps, documents, and email notifications, supporting checks before sharing sensitive information or interacting with files that may impersonate internal content.

## Evidence and limitations

Administrators could disable the feature at the domain and organizational levels, and users had no separate setting. The source described risk indicators and provided no effectiveness data for preventing data exfiltration or phishing; a badge should not be treated as a determination that content is malicious.

[Source](https://workspaceupdates.googleblog.com/2026/05/improvements-to-out-of-domain-file-level-warnings.html)
