---
article_id: 3adf7bc341da88e8cb63
source_content_hash: 2ea6a083f5c9612d02fc59881214c7891186131149039cedea89148acfe51fff
source_summary_hash: f840b7127afc5c785bb6164ae025f75f4d9602477f08a564c493c43f0b64141b
generated_at: '2026-11-16T11:09:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sheets now fully supports importing Excel pivot tables that are backed
  by table ranges
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:50+00:00'
  input_hash: 0474f40c55d9cba1c30fbfdb407eec95e846bcd3e392b8ba3201338ba1ecfd57
---

# Improved Excel file importing in Google Sheets: tables and linked pivot tables

The blog introduces two improvements when importing Microsoft Excel files into Google Sheets: Excel tables now import seamlessly as Sheets tables, and Sheets fully supports importing Excel pivot tables backed by table ranges. Previously, Excel tables did not convert to Sheets tables and pivot tables linked to tables were replaced with static grids; the updates keep data structures and formatting intact so imported spreadsheets are usable without manual reconstruction.

## Practical use

Users migrating from Excel to Sheets retain table structure and formatting, avoiding the need to manually rebuild pivot tables that previously degraded into static grids.

## Evidence and limitations

Table imports were already available in Rapid and Scheduled Release domains; linked pivot table imports began gradual rollout on August 11, 2026 (up to 15 days for visibility); neither feature has admin controls; available to all Google Workspace customers and personal Google account users.

[Source](https://workspaceupdates.googleblog.com/2026/08/improved-file-import-google-sheets-tables.html)
