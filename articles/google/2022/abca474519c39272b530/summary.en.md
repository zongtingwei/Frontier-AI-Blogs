---
article_id: abca474519c39272b530
source_content_hash: 7ddb4371b70a1bd402e7ab1618bfbcbfe4f4c89735f7dbea58a772deee4a0ae4
source_summary_hash: 39d48a1fc2d8cf2fc51eb6cdf53b5582cf0bcdba8be3109c3dfd4d39e97d3525
generated_at: '2026-11-16T12:45:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: exported log data streams will be near-real time (under 10 minutes)
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:35+00:00'
  input_hash: f82860307c3560da79bc075de9a162a128c3d5fefab2630f255537a77fff25d4
---

# Export log data to BigQuery in near real time

Previously, Google Workspace log exports used a daily sync and could return data up to three days old; this update reduces the export stream delay to under ten minutes. Once service log exports to BigQuery are configured, no additional administrator control is required, and the feature is limited to specified Enterprise and Education editions.

## Practical use

It is useful for more timely security threat monitoring, activity analysis, and customized reporting.

## Evidence and limitations

The blog specifies a near-real-time target of under ten minutes, not instantaneous delivery. The feature is unavailable to the listed Essentials, Business, certain Enterprise and Education editions, Frontline, Nonprofits, legacy G Suite customers, and personal accounts.

[Source](https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html)
