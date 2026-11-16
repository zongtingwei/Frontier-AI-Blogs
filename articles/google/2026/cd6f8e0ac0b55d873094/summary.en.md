---
article_id: cd6f8e0ac0b55d873094
source_content_hash: d5d669615e2ae84d10eef4cc86862110eaae71abcef53c6be0ff484ccdbff97d
source_summary_hash: df4ab7e1ce6073633dd205e6e06e1bbf727be5a223baf9eac8cba52fce6f2178
generated_at: '2026-11-16T11:31:56+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Anomaly detection in Connected Sheets allows users to distinguish between
  expected trends and true outliers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:56+00:00'
  input_hash: 4febf0af40fff7fd48db4d4e3501c55dba54f261ba058a7a53d0170b9aff7221
---

# Connected Sheets Detects Time-Series Anomalies with BigQuery ML and TimesFM

The blog introduces time-series anomaly detection in Connected Sheets, using BigQuery ML and TimesFM for zero-shot analysis of BigQuery data without manual model training or SQL. Users could configure the time period, input filters, and an anomaly probability threshold defaulting to 0.95 through a side panel; results included an is_anomaly flag and lower- and upper-bound columns for sorting and filtering. Anomaly detection extracts could also refresh on a schedule, and the announcement stated that the feature was available at the time.

## Practical use

Analysts could configure anomaly screening directly in Sheets, inspect flags and intervals, and schedule refreshes to establish a workflow for ongoing observation of time-series changes.

## Evidence and limitations

Access required permissions to a billing-enabled BigQuery project. The announcement covered all Workspace customers and personal Google account users, with no administrator control. The value 0.95 was a default threshold, not an accuracy score; the text provided no detection benchmarks, false-positive rates, or cost figures, and anomaly flags alone do not explain causes.

[Source](https://workspaceupdates.googleblog.com/2026/05/easily-identify-data-irregularities-with-anomaly-detection-in-Connected-Sheets.html)
