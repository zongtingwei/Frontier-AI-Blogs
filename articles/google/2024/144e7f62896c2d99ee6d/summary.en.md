---
article_id: 144e7f62896c2d99ee6d
source_content_hash: d9957012ba0517f55ba4680e1930b82c0be6084db197b611a61533bdbd16c929
source_summary_hash: ff20e973a146fac706ca91b4305b3c30aabd93b7ea91f389e315ba3cc71a8349
generated_at: '2026-11-16T11:42:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now import and convert sensitive Excel files into Google Sheets
  with client-side encryption
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:36+00:00'
  input_hash: 38cd6a9c3231fc5f0a1eda309b7d44c2fec29f6420220c170c11fe02ea46a47f
---

# Import and convert sensitive Excel files into client-side encrypted Sheets

The blog announces general availability for importing sensitive Excel files into client-side encrypted Google Sheets. Users can collaborate across Excel and Sheets while retaining the key-control benefits of client-side encryption. Only .xlsx files are supported; unsupported Excel features are ignored during import, with a 100 MB file limit and a maximum of 10 million imported cells. Administrators can enable client-side encryption at the domain, organizational-unit, or group level.

## Practical use

Teams can process sensitive Excel data in Google Sheets while maintaining organizational control over encryption keys and the identity service used for authentication.

## Evidence and limitations

The feature is limited to Enterprise Plus, Education Plus, and Education Standard customers. Other Excel or tabular formats are unsupported, and imports are constrained to 100 MB and 10 million cells; unsupported Excel features are ignored and client-side encryption must be enabled by an administrator.

[Source](https://workspaceupdates.googleblog.com/2024/02/import-convert-excel-files-into-client-side-encrypted-google-sheets-now-generally-available.html)
