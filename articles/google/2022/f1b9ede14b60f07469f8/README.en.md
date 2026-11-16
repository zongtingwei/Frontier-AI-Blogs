# Unified Gmail logs experience in BigQuery

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-10

The blog explains that existing Google Workspace customers with BigQuery Export enabled will move Gmail logs to Google Workspace logs and reports in BigQuery, while new customers will be guided to create a Workspace BigQuery project. During the migration, Gmail data will temporarily be exported to both the previous Gmail-only project and the new or existing Workspace project. After the merger, administrators will access Workspace audit events in one place and will no longer be able to use Gmail logs in BigQuery from the Admin console.

## Practical use

It helps administrators consolidate Gmail audit data and migrate existing views, queries, and scripts to the unified logs location.

## Evidence and limitations

Dual export affects BigQuery quotas, refresh frequency, and log-export costs; the blog strongly recommends turning off exports to the old Gmail-only projects. Availability is limited to the Enterprise and Education editions listed in the blog and excludes the other listed editions and legacy G Suite Basic and Business.

[Source](https://workspaceupdates.googleblog.com/2022/08/unified-experience-for-workspace-logs-in-bigquery.html)
