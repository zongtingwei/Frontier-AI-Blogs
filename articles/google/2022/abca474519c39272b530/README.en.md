# Export log data to BigQuery in near real time

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-18

Previously, Google Workspace log exports used a daily sync and could return data up to three days old; this update reduces the export stream delay to under ten minutes. Once service log exports to BigQuery are configured, no additional administrator control is required, and the feature is limited to specified Enterprise and Education editions.

## Practical use

It is useful for more timely security threat monitoring, activity analysis, and customized reporting.

## Evidence and limitations

The blog specifies a near-real-time target of under ten minutes, not instantaneous delivery. The feature is unavailable to the listed Essentials, Business, certain Enterprise and Education editions, Frontline, Nonprofits, legacy G Suite customers, and personal accounts.

[Source](https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html)
