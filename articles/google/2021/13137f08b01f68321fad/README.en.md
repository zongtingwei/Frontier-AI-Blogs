# Updates to Google Workspace Public Status Dashboard and Service Status Alerts

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-19

Google updated the Google Workspace Public Status Dashboard experience and enhanced Apps outage alerts: admins could configure the system-defined rule to deliver alerts to the Alert Center and retrieve them via the Alert Center API (AppsOutage alert type), enabling integration with existing alerting or ticketing systems. Email notifications gained a structured format with issue details and affected service status, and the sender address changed from workspace-noreply@google.com to google-workspace-alerts-noreply@google.com. The dashboard location was unchanged and RSS feeds remained supported.

## Practical use

Admins can learn the two required actions: taking steps to view alerts in the Alert Center (required even if email alerts are configured) and updating email routing or filtering rules for the new sender address. Developers can use the AppsOutage API type for integration.

## Evidence and limitations

The email subject stays the same, but the sender address change requires manual updates to filters; the refreshed dashboard was expected to be available by July 21, 2021; there is no end-user impact.

[Source](https://workspaceupdates.googleblog.com/2021/07/google-workspace-public-status-dashboard-and-service-status-alerts-updates.html)
