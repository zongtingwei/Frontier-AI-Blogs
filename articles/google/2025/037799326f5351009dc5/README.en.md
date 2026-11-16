# Google Chat adds app event logs and usage insights

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-06

The blog introduced app-related events in Chat event logs, helping administrators see which apps were added to which spaces, apps added in a particular space, removal records and who performed them, and popular apps across the organization. Logs were collected by default and could at the time be accessed through the Reports API or exported to BigQuery for queries and visualizations; the post showed a Looker chart built from exported data. Access through the Security Investigation Tool was still described as coming soon, with no action required from end users.

## Practical use

Supports mapping apps to spaces, tracing app removals, and building reports on app adoption within an organization.

## Evidence and limitations

The Reports API was available to all Workspace customers. BigQuery access was limited to Frontline Standard and Plus, Enterprise Standard and Plus, Education Standard and Plus, and Enterprise Essentials Plus. Announced future SIT access also included Cloud Identity Premium; the post did not define the specific metric for app popularity.

[Source](https://workspaceupdates.googleblog.com/2025/10/more-insight-chat-app-usage-logs.html)
