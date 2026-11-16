---
article_id: 1ada0632d9885607e41a
source_content_hash: 3829600a6727c802b98bfa7a262fd0fe8a3d3c09e7bd4a08bb08b7e6dde90e39
source_summary_hash: 9cd4e68ea4e109f771823640e94d87abc2d2a6d9c5be57a276ccad54f3e99dbf
generated_at: '2026-11-16T12:50:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re now improving the API by making it possible to programmatically
  create and manage exports
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:49+00:00'
  input_hash: 85b5ad57c60fa94a0276aefe2450de0a258d20a749bf613995337d520d532801
---

# Programmatically manage exports with the Google Vault API

The blog introduces export management in the Google Vault API, extending its existing support for matters and holds. The API could create exports of matching messages and files, list exports for a matter, retrieve export status and download completed exports through the Cloud Storage API, and delete exports that were no longer needed.

## Practical use

Administrators and business systems could integrate Vault exports into existing processes to submit, track, download, and clean up exports associated with legal matters.

## Evidence and limitations

The capability was for administrators and applied to G Suite Business, Education, Enterprise, Enterprise for Education, and users with a Vault add-on license. The original described API operations and did not guarantee the contents of an export or any legal outcome.

[Source](https://workspaceupdates.googleblog.com/2018/08/google-vault-export-api.html)
