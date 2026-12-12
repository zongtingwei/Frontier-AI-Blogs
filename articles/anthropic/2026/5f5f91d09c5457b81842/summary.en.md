---
article_id: 5f5f91d09c5457b81842
source_content_hash: 01286b726f6a8fdb354a3b93119abcd766df6b2d988ec08ab7bf0c4be46e33a0
source_summary_hash: b4796a30767b4320c210f47f636f65a33c43472a662fa6d97c3efdae54b0bffa
generated_at: '2026-12-12T02:41:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Uptime is now calculated from the share of requests that succeed in
  each five-minute window
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:39+00:00'
  input_hash: 617802db527ab1b271ef46a61fd533b83d23308e0eec992e6fc281c8f7a31c40
---

# Claude Status Page Now Calculates Uptime from Successful Requests

Claude began displaying status-page uptime as the share of successful requests in each five-minute window rather than deriving it solely from posted incidents, with separate reporting for each Claude API model class, claude.ai, and Claude Code. Server errors, including 529, count as failures, while 4xx client errors, including 429, are excluded. Incident-based uptime remains available, daily ranges and monthly figures can be downloaded, and customer SLAs are unchanged.

## Practical use

Request outcomes can be used to track availability by service and model class and cross-checked against the retained incident-based measure and downloadable data.

## Evidence and limitations

The metric is aggregated over five minutes and excludes 4xx errors, so it does not directly represent an individual user's or request's experience. The measurement change does not alter SLAs.

[Source](https://claude.com/changelog/status-page-uptime-from-requests)
