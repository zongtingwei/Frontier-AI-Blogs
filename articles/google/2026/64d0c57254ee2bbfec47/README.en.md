# Connected Sheets improves refreshes for complex BigQuery queries

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

Connected Sheets began reusing running and recently completed BigQuery queries across manual and scheduled refreshes. When a manual query exceeds 30 minutes, the timeout message now offers Check status, reconnecting to the existing job and loading results when it finishes instead of starting a duplicate. If a scheduled refresh times out, the next run within 24 hours automatically picks up completed results. Query reuse is on by default for new scheduled refreshes, has no admin control, and began gradual rollout on December 15, 2026.

## Practical use

The update can reduce duplicate BigQuery jobs for large datasets and complex queries and identifies the scheduled-refresh setting that controls reuse.

## Evidence and limitations

Scheduled reuse is limited to a 24-hour window. No measured runtime or cost savings are reported, and availability requires Workspace access to BigQuery in Connected Sheets.

[Source](https://workspaceupdates.googleblog.com/2026/12/more-reliable-refreshes-for-complex-BigQuery-queries-in-Connected-Sheets.html)
