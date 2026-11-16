# Google Drive Inventory Reporting Adds Detailed My Drive Permissions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-27

The blog introduced expanded permission information in Drive Inventory Reporting: its BigQuery-based file metadata reports gained detailed permissions for My Drive files and folders. Administrators could examine three fields consistently across shared drive and My Drive files: whether a permission was inherited, the permission type, and the user’s primary role. The update was available to both Rapid and Scheduled Release domains at the time and required no end-user action.

## Practical use

The fields provide consistent data for administrators reviewing permission inheritance, user roles, and access configurations across storage areas, supporting access-risk identification and compliance reviews.

## Evidence and limitations

Report generation was restricted to Enterprise Standard and Plus, Education Standard and Plus, Enterprise Essentials Plus, and Cloud Identity Premium; end users included in reports were not restricted by edition. The article described fields and eligibility, without demonstrating automatic detection of every risk or guaranteed compliance.

[Source](https://workspaceupdates.googleblog.com/2025/02/google-drive-inventory-reporting-richer-insights.html)
