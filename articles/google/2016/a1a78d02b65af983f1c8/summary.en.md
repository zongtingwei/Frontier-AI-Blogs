---
article_id: a1a78d02b65af983f1c8
source_content_hash: 26bad0cee45e4b858ceba178c090df23798f98aadf253ec4a39e1db530c922c3
source_summary_hash: 2969558df7454a358526e67cca13d3932b91bd4a003c609852f1fa7202873deb
generated_at: '2026-11-16T12:54:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: when users upload files that have the same filename as an existing
  file, they’ll be deduplicated
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:02+00:00'
  input_hash: 86bc08dd48489ce3eb811581b546abf96083a77e3dc8a14277ae3aa83e715866
---

# Google Drive Improves Deduplication for Uploaded Files

Google Drive changed how it handled files downloaded from Drive, modified locally, and uploaded again. When a file with the same filename as an existing file was uploaded, Drive deduplicated it and placed the old file in revision history; folders with the same name were merged as well. Users who wanted a separate copy could click “Keep as separate file” after upload. The blog said the feature was available on the web for Rapid release users at that time.

## Practical use

Useful for repeatedly uploading revised files, reducing duplicates while preserving a way to return to an earlier version.

## Evidence and limitations

Deduplication was described in terms of matching filenames, but the blog did not state all rules for same-name files with different contents. Availability and rollout reflect the status reported at that time.

[Source](https://workspaceupdates.googleblog.com/2016/09/improving-deduplication-flow-when.html)
