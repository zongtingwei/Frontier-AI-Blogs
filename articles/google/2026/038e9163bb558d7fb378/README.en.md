# Workspace audit logs expand resource ownership, actor, and device fields

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-29

The blog describes three enhancements to Workspace audit logs: owner type and identity details within resource attributes, broader log-source coverage for resources and actor application information, and a new user device information attribute. Device fields include device ID, operating system version, and device type, providing investigation context in investigation tools, the Admin SDK Reports API, SecOps, and BigQuery; rollout was scheduled to begin on April 29, 2026, with up to 15 days for visibility.

## Practical use

Useful for planning resource ownership checks, tracing action origins, and analyzing device context during security investigations, as well as identifying new fields to incorporate into existing log analysis workflows.

## Evidence and limitations

Availability was limited to Workspace editions with eligible audit log licenses. Supported data sources differ by attribute, so not every log can be assumed to contain every field. The article provides no measured detection accuracy or investigation efficiency results.

[Source](https://workspaceupdates.googleblog.com/2026/04/workspace-audit-logs-new-functionality-and-expanded-event-fields-in-the-admin-console.html)
