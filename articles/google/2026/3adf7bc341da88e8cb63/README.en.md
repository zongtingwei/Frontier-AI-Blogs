# Improved Excel file importing in Google Sheets: tables and linked pivot tables

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-11

The blog introduces two improvements when importing Microsoft Excel files into Google Sheets: Excel tables now import seamlessly as Sheets tables, and Sheets fully supports importing Excel pivot tables backed by table ranges. Previously, Excel tables did not convert to Sheets tables and pivot tables linked to tables were replaced with static grids; the updates keep data structures and formatting intact so imported spreadsheets are usable without manual reconstruction.

## Practical use

Users migrating from Excel to Sheets retain table structure and formatting, avoiding the need to manually rebuild pivot tables that previously degraded into static grids.

## Evidence and limitations

Table imports were already available in Rapid and Scheduled Release domains; linked pivot table imports began gradual rollout on August 11, 2026 (up to 15 days for visibility); neither feature has admin controls; available to all Google Workspace customers and personal Google account users.

[Source](https://workspaceupdates.googleblog.com/2026/08/improved-file-import-google-sheets-tables.html)
