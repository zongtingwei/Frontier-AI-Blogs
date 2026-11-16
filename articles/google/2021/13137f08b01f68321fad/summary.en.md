---
article_id: 13137f08b01f68321fad
source_content_hash: f585d6b6c6326c29fcaa869fc97e03ff3d9fbe4f5dc48bb6f2aa757d47f5a066
source_summary_hash: 106e7a190a8426c0356c5aecbd86def1ff74a2ba7de2d78c6a377881ccd2ce50
generated_at: '2026-11-16T11:52:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you can now configure the rule to also deliver Apps outage alerts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:24+00:00'
  input_hash: fc28bfbae5eb8c23577a774f94a373fb783bd8150687754f6f4c59d82010ee31
---

# Updates to Google Workspace Public Status Dashboard and Service Status Alerts

Google updated the Google Workspace Public Status Dashboard experience and enhanced Apps outage alerts: admins could configure the system-defined rule to deliver alerts to the Alert Center and retrieve them via the Alert Center API (AppsOutage alert type), enabling integration with existing alerting or ticketing systems. Email notifications gained a structured format with issue details and affected service status, and the sender address changed from workspace-noreply@google.com to google-workspace-alerts-noreply@google.com. The dashboard location was unchanged and RSS feeds remained supported.

## Practical use

Admins can learn the two required actions: taking steps to view alerts in the Alert Center (required even if email alerts are configured) and updating email routing or filtering rules for the new sender address. Developers can use the AppsOutage API type for integration.

## Evidence and limitations

The email subject stays the same, but the sender address change requires manual updates to filters; the refreshed dashboard was expected to be available by July 21, 2021; there is no end-user impact.

[Source](https://workspaceupdates.googleblog.com/2021/07/google-workspace-public-status-dashboard-and-service-status-alerts-updates.html)
