---
article_id: aa725f8115321ebb5167
source_content_hash: ee96153b13c06edbcf9551610b8980559d851f7d20e2c73912f485dcc4134a02
source_summary_hash: b3463ee17e9713cc886e7986d8619e1f6fdd8144ebc9bfd4f44b3dd54d4c07f6
generated_at: '2026-11-16T11:43:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: you can now import and convert sensitive Excel files into Google Sheets
  with client-side encryption
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:27+00:00'
  input_hash: 627494b3c76b61a945fc9c4458a02dae25f2671ceddfeeb279142ae1c65da96d
---

# Import Encrypted Excel Files into Client-Side Encrypted Google Sheets

The blog introduces an open-beta feature for importing and converting sensitive encrypted Excel files into client-side encrypted Google Sheets. The original encrypted Excel file is unchanged when the encrypted Sheets file is edited. Only encrypted .xlsx files are supported; unsupported Sheets features are ignored, with limits of 20 MB and 5 million cells.

## Practical use

Organizations can process spreadsheet data within client-side encryption while retaining the original Excel file, supporting controlled migration and collaborative editing.

## Evidence and limitations

The feature is in open beta and limited to Enterprise Plus, Education Standard, and Education Plus. Other Excel or tabular formats are unsupported, and file-size, cell-count, and compatibility limits apply.

[Source](https://workspaceupdates.googleblog.com/2023/08/import-convert-excel-files-into-client-side-encrypted-google-sheets.html)
