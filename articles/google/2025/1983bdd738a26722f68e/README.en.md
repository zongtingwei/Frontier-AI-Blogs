# Google Workspace Updates Admin Audit Log Event Structure

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-29

The blog introduced schema and event-modeling changes for selected administrator audit logs covering account security, Gmail, Drive settings, and other administrator-defined settings, aiming to make logs clearer, more detailed, and more precise. The update changed event names, types, and volumes, potentially making some legacy events redundant; administrators might need to adjust queries, alerts, and reports, while old and new events would remain available to support migration.

## Practical use

The post provides a basis for planning audit-query and alert migration and using more granular logs to investigate security incidents and data usage.

## Evidence and limitations

The post did not list individual event changes and referred readers to a linked help document for the complete list. Availability was limited to Workspace licenses eligible for audit logs; gradual rollout was scheduled to start on October 29, 2025, with up to 15 days for visibility.

[Source](https://workspaceupdates.googleblog.com/2025/10/enhanced-admin-audit-log-events.html)
