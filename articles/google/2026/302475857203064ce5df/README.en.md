# Admin console adds Gemini Notebook usage metrics

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

Google Workspace administrators could then view organization-level and user-level Gemini Notebook usage in Gemini reports within the Admin console. The organization-level table counted summarization or generation actions and unique users, filtered by date range, organizational unit, or group; the user-level table compared adoption with other Workspace apps and supported table or raw-data export. Administrators could also analyze five event types through Admin SDK Reports API under gemini_in_workspace_apps or BigQuery logs, although proactively generated notebook guides were logged as background activity and excluded from active-use totals. Metrics were available by default, had no end-user setting, and covered Workspace customers with access to Gemini reports.

## Practical use

Administrators can identify highly adopted teams, target onboarding and training, and feed usage events into existing audit or BigQuery analysis workflows.

## Evidence and limitations

Access required Gemini reports. Background notebook-guide generation was excluded from active-use totals, and the metrics measured actions and adoption rather than content quality, time savings, or business outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/12/view-gemini-notebook-usage-metrics-in-the-Gemini-reports-dashboard-in-the-Admin-console.html)
