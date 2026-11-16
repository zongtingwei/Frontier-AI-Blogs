# Google Meet hardware Device ID replacement and transition arrangements

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-09

The blog announced that a new Device ID would replace the Legacy ID for Google Meet hardware across Admin console device pages, device URLs, audit logs and BigQuery exports, bulk operations, and quality-tool filtering. New logs would use the new ID while historical logs remained unchanged; different IDs could appear for the same device during rollout, followed by a six-month compatibility period accepting both IDs in URLs, bulk uploads, the device list, and the quality tool before Legacy ID support ended.

## Practical use

Helps administrators review device inventories, bulk-update files, management links, and log-correlation workflows when planning migration to the new ID.

## Evidence and limitations

The change covered Workspace customers with Meet hardware and required no end-user action. Rollout was scheduled to start on March 23, 2026, with expected completion by April 6; the six-month compatibility period depended on actual rollout completion, which the source did not confirm.

[Source](https://workspaceupdates.googleblog.com/2026/03/new-device-id-for-google-meet-hardware.html)
