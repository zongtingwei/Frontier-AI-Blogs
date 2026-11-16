---
article_id: fdf016e88c02fe82f728
source_content_hash: a5651212cc02ec8ed476c6e126bac7b27fde8b903d5fa1f7bf55c78102b94474
source_summary_hash: d1f6ddfa584289ccf4fe43a90d70d82621bfd78aff305e1e33a8cfbb724c5521
generated_at: '2026-11-16T11:47:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When enabled, users can synchronize their Google Drive, Docs, Sheets,
  and Slides files with Drive for Desktop
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:17+00:00'
  input_hash: 68543c593a321c55032e7029251a38e499479e5b976b3a2322d1ded9e19d6c15
---

# Synchronizing Client-Side Encrypted Files with Google Drive for Desktop

The blog says that eligible Google Workspace administrators can update client-side encryption settings so users can synchronize Google Drive, Docs, Sheets, and Slides files with Drive for Desktop on Windows and Mac OS. Synchronized encrypted files appear as shortcuts on Windows and symbolic links on Mac OS, and client-side encryption users can also encrypt and upload local files.

## Practical use

Useful for organizations that need desktop access to and upload of client-side encrypted files, with Drive for Desktop configured through the identity provider.

## Evidence and limitations

Administrators must add a new Drive for Desktop Client ID. File Provider support for Mac OS was still planned for a future release at the time; local-file encryption and upload was limited to specified editions including Enterprise Plus, Education Standard, and Education Plus.

[Source](https://workspaceupdates.googleblog.com/2022/06/synchronize-cse-files-with-drive-for-desktop.html)
