# Google Sheets Adds Direct BigQuery Import for Large CSV Analysis

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-12

The blog introduced an option to import data directly into BigQuery when opening a large CSV from Drive or using the Data > Data Connectors menu in Sheets, then analyze the entire dataset with charts, pivot tables, and formulas through Connected Sheets. The entry point aimed to reduce separate pipelines, processing tools, or repeated uploads previously needed for preparation and was enabled by default for users with permission to write to BigQuery tables. Gradual rollouts for Rapid Release and Scheduled Release domains began on November 3 and 18, 2025, respectively, each with up to 15 days for visibility.

## Practical use

This supports planning CSV analysis workflows that exceed native Sheets upload capabilities, connecting ingestion with spreadsheet analysis and identifying required BigQuery write permissions in advance.

## Evidence and limitations

The announcement covered all Workspace customers, Workspace Individual subscribers, and personal Google accounts, but use still required write permissions. “Any size” is the source's description; it provides no capacity, cost, or performance test data.

[Source](https://workspaceupdates.googleblog.com/2025/11/analyze-large-scale-csv-files-in-google-sheets.html)
