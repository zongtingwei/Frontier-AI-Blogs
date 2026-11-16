---
article_id: 89eba1eb8afa630d5147
source_content_hash: 58275ad8e15d3d3c1a6cd496e20a727b2392006a615270795d19b4fae7ae660f
source_summary_hash: a86b2f98e7fcc7ad1af34b36fab8add289b0d9bbbdf22396f2bc79bfc552ebc7
generated_at: '2026-11-16T11:43:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Pivot tables have been expanded to 50,000 rows (previously 30,000)
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:51+00:00'
  input_hash: e690963be06684d0354bab369393cb0a8a6463fe6b6cd6897708d68ef4c08243
---

# Increased row limits in Connected Sheets for BigQuery

Connected Sheets increased the BigQuery result limit for pivot tables from 30,000 to 50,000 rows and for data extracts from 25,000 to 50,000 rows. The blog also reports performance improvements for operations such as creating pivot tables, deleting extracts, cutting, copying and pasting data, inserting rows, and deleting columns.

## Practical use

Useful for analyzing larger BigQuery query results in Google Sheets; users can set an extract limit up to 50,000 rows through the extract editor.

## Evidence and limitations

Users must have BigQuery configured, access to the relevant tables or views, and permission to use Connected Sheets, pivot tables, and extracts. The default extract limit remains 25,000 rows. The blog describes the limits rolled out in 2023.

[Source](https://workspaceupdates.googleblog.com/2023/09/increased-row-limits-in-connected-sheets.html)
