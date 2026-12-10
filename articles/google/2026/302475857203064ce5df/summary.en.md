---
article_id: 302475857203064ce5df
source_content_hash: de461a127dc81e298f95832e0e1eb0af425bed69cee2dd42d731cb126ce8f91b
source_summary_hash: 46ce30821104cc2c734e737969772753edd58904ab3ea4e8a9b62a551db2a8e2
generated_at: '2026-12-10T07:39:41+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Google Workspace administrators can now access usage metrics for Gemini
  Notebook in the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:41+00:00'
  input_hash: 5167e1a33d40d6d5aa592d8d7dedd007bfa530389a4e118d6cb2ce90d2287bf6
---

# Admin console adds Gemini Notebook usage metrics

Google Workspace administrators could then view organization-level and user-level Gemini Notebook usage in Gemini reports within the Admin console. The organization-level table counted summarization or generation actions and unique users, filtered by date range, organizational unit, or group; the user-level table compared adoption with other Workspace apps and supported table or raw-data export. Administrators could also analyze five event types through Admin SDK Reports API under gemini_in_workspace_apps or BigQuery logs, although proactively generated notebook guides were logged as background activity and excluded from active-use totals. Metrics were available by default, had no end-user setting, and covered Workspace customers with access to Gemini reports.

## Practical use

Administrators can identify highly adopted teams, target onboarding and training, and feed usage events into existing audit or BigQuery analysis workflows.

## Evidence and limitations

Access required Gemini reports. Background notebook-guide generation was excluded from active-use totals, and the metrics measured actions and adoption rather than content quality, time savings, or business outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/12/view-gemini-notebook-usage-metrics-in-the-Gemini-reports-dashboard-in-the-Admin-console.html)
