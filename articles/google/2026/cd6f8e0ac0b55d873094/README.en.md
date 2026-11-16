# Connected Sheets Detects Time-Series Anomalies with BigQuery ML and TimesFM

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

The blog introduces time-series anomaly detection in Connected Sheets, using BigQuery ML and TimesFM for zero-shot analysis of BigQuery data without manual model training or SQL. Users could configure the time period, input filters, and an anomaly probability threshold defaulting to 0.95 through a side panel; results included an is_anomaly flag and lower- and upper-bound columns for sorting and filtering. Anomaly detection extracts could also refresh on a schedule, and the announcement stated that the feature was available at the time.

## Practical use

Analysts could configure anomaly screening directly in Sheets, inspect flags and intervals, and schedule refreshes to establish a workflow for ongoing observation of time-series changes.

## Evidence and limitations

Access required permissions to a billing-enabled BigQuery project. The announcement covered all Workspace customers and personal Google account users, with no administrator control. The value 0.95 was a default threshold, not an accuracy score; the text provided no detection benchmarks, false-positive rates, or cost figures, and anomaly flags alone do not explain causes.

[Source](https://workspaceupdates.googleblog.com/2026/05/easily-identify-data-irregularities-with-anomaly-detection-in-Connected-Sheets.html)
