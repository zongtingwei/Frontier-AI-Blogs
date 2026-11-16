# Security Investigation Tool Adds CSV Export

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-15

In addition to Google Sheets, administrators can download log-event data from the security investigation tool as a CSV file for analysis outside the tool, with a limit of 100,000 rows. Sharing permissions for exported Sheets follow the domain configuration, so data may be visible to everyone if newly created files are configured for broad sharing.

## Practical use

Useful for sending security logs to offline analysis, scripts, or audit workflows while retaining large event datasets outside the investigation tool.

## Evidence and limitations

CSV exports are limited to 100,000 rows; administrators must review domain sharing settings because exported Sheets may expose data more broadly than intended.

[Source](https://workspaceupdates.googleblog.com/2022/06/csv-exports-for-security-investigation-tool-data.html)
