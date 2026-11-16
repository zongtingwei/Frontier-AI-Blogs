# Increased row limits in Connected Sheets for BigQuery

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-09-08

Connected Sheets increased the BigQuery result limit for pivot tables from 30,000 to 50,000 rows and for data extracts from 25,000 to 50,000 rows. The blog also reports performance improvements for operations such as creating pivot tables, deleting extracts, cutting, copying and pasting data, inserting rows, and deleting columns.

## Practical use

Useful for analyzing larger BigQuery query results in Google Sheets; users can set an extract limit up to 50,000 rows through the extract editor.

## Evidence and limitations

Users must have BigQuery configured, access to the relevant tables or views, and permission to use Connected Sheets, pivot tables, and extracts. The default extract limit remains 25,000 rows. The blog describes the limits rolled out in 2023.

[Source](https://workspaceupdates.googleblog.com/2023/09/increased-row-limits-in-connected-sheets.html)
