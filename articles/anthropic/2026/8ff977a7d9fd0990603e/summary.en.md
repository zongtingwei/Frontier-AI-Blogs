---
article_id: 8ff977a7d9fd0990603e
source_content_hash: a295c94ef5a9a417a765b9a2c08c82a4b7fb7eb4ff0b3fd32f3c06dae8ce7562
source_summary_hash: f238da36c465741471889de6ad3a221338180301fda39ae840d7e792731adb05
generated_at: '2026-12-04T12:15:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: data typically refreshes within 4 hours but can take up to 24
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:40+00:00'
  input_hash: 68649909e2c06e06b3da374b1ec44554a2e51106a3a7380b37881703b38c44ca
---

# Usage and Cost Analytics API Launches in Beta

The blog announced that the Usage and Cost Analytics API was available in beta, reporting token usage and costs for Claude Console and Claude Enterprise organizations through the same endpoints. Results could be filtered and grouped by model, workspace, API key (Console only), or the user or service account behind each request, with daily, hourly, or per-minute buckets. Requests required the analytics-usage-cost-2026-08-24 header; data typically refreshed within 4 hours but could take up to 24.

## Practical use

The API can support cost analysis and internal reporting by model, workspace, or request owner at different time granularities. The documentation also explains how to migrate from the older interfaces.

## Evidence and limitations

This was a beta feature at the time of the announcement. The Usage and Cost API and the usage and cost report endpoints of the Claude Enterprise Analytics API became legacy but remained supported; API key grouping was available only for Console.

[Source](https://claude.com/changelog/usage-cost-analytics-api)
