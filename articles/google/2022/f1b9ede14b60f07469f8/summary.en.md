---
article_id: f1b9ede14b60f07469f8
source_content_hash: 21a209b0e13b43942559e84d717eb5b26a2a5d10dd3b7d4f9e10b09d23f85fce
source_summary_hash: c0155a95b95718aba2a05f37b60568386f7656dafe895ed0ab0438ce4211aed4
generated_at: '2026-11-16T12:44:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This change will only impact existing Google Workspace customers, who
  have BigQuery Export enabled
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:38+00:00'
  input_hash: 5921142cd811e2eea2cae8150924b68d065c923f10e35e3db8a610769e3bd3b9
---

# Unified Gmail logs experience in BigQuery

The blog explains that existing Google Workspace customers with BigQuery Export enabled will move Gmail logs to Google Workspace logs and reports in BigQuery, while new customers will be guided to create a Workspace BigQuery project. During the migration, Gmail data will temporarily be exported to both the previous Gmail-only project and the new or existing Workspace project. After the merger, administrators will access Workspace audit events in one place and will no longer be able to use Gmail logs in BigQuery from the Admin console.

## Practical use

It helps administrators consolidate Gmail audit data and migrate existing views, queries, and scripts to the unified logs location.

## Evidence and limitations

Dual export affects BigQuery quotas, refresh frequency, and log-export costs; the blog strongly recommends turning off exports to the old Gmail-only projects. Availability is limited to the Enterprise and Education editions listed in the blog and excludes the other listed editions and legacy G Suite Basic and Business.

[Source](https://workspaceupdates.googleblog.com/2022/08/unified-experience-for-workspace-logs-in-bigquery.html)
