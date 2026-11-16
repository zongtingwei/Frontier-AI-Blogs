---
article_id: af9e2bc64a63d28a350b
source_content_hash: 5b9795d77361442f96fb4af90bb4160b303c73eb5163f95c533443026b8d85ae
source_summary_hash: a005fff4648ef004e40a1a4a39d1cca239cad4caaf2021dca4c5cb69b0593b7d
generated_at: '2026-11-16T11:34:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This new connectivity expedites the analysis workflow by allowing users
  to directly ingest large datasets
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:32+00:00'
  input_hash: 176e40c844c3f247972d473bdf37f0108c15b8ccc423096ed4d396d3e77ddbb7
---

# Google Sheets Adds Direct BigQuery Import for Large CSV Analysis

The blog introduced an option to import data directly into BigQuery when opening a large CSV from Drive or using the Data > Data Connectors menu in Sheets, then analyze the entire dataset with charts, pivot tables, and formulas through Connected Sheets. The entry point aimed to reduce separate pipelines, processing tools, or repeated uploads previously needed for preparation and was enabled by default for users with permission to write to BigQuery tables. Gradual rollouts for Rapid Release and Scheduled Release domains began on November 3 and 18, 2025, respectively, each with up to 15 days for visibility.

## Practical use

This supports planning CSV analysis workflows that exceed native Sheets upload capabilities, connecting ingestion with spreadsheet analysis and identifying required BigQuery write permissions in advance.

## Evidence and limitations

The announcement covered all Workspace customers, Workspace Individual subscribers, and personal Google accounts, but use still required write permissions. “Any size” is the source's description; it provides no capacity, cost, or performance test data.

[Source](https://workspaceupdates.googleblog.com/2025/11/analyze-large-scale-csv-files-in-google-sheets.html)
