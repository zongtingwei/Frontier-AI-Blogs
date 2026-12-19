---
article_id: 64d0c57254ee2bbfec47
source_content_hash: 020fef32b498fd3368d0e0a43b73fe305d002aa0fab1dd877926543537ba2b3c
source_summary_hash: 4e069bee57b2531d6f48ac5ec2edfffbc279f6d5d4446a6d30294ae1d9d266c1
generated_at: '2026-12-19T06:29:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Connected Sheets now reuses running and recently completed BigQuery
  queries
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:36+00:00'
  input_hash: 3ce376311b88450ae9fa4ec75f642c2d7558ce183dedb4636d41c3f1c26aacd6
---

# Connected Sheets improves refreshes for complex BigQuery queries

Connected Sheets began reusing running and recently completed BigQuery queries across manual and scheduled refreshes. When a manual query exceeds 30 minutes, the timeout message now offers Check status, reconnecting to the existing job and loading results when it finishes instead of starting a duplicate. If a scheduled refresh times out, the next run within 24 hours automatically picks up completed results. Query reuse is on by default for new scheduled refreshes, has no admin control, and began gradual rollout on December 15, 2026.

## Practical use

The update can reduce duplicate BigQuery jobs for large datasets and complex queries and identifies the scheduled-refresh setting that controls reuse.

## Evidence and limitations

Scheduled reuse is limited to a 24-hour window. No measured runtime or cost savings are reported, and availability requires Workspace access to BigQuery in Connected Sheets.

[Source](https://workspaceupdates.googleblog.com/2026/12/more-reliable-refreshes-for-complex-BigQuery-queries-in-Connected-Sheets.html)
