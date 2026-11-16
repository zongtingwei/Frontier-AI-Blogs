# Data Migration Log Events Added to the Admin Console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-17

The blog announced that log events for the new data migration service could be accessed through the audit and investigation tool and the security investigation tool, allowing administrators to search for migration initiators, data types, setup or execution times, and migration progress. Customers with access to the security investigation tool could also inspect migrated objects, troubleshoot issues, and create custom rules; selected editions supported BigQuery exports, whose gradual rollout began on June 17, 2025, with up to 15 days for visibility.

## Practical use

Administrators can use these logs to track migration responsibility and progress, locate issues, and, where eligible, conduct further analysis and create custom reports in BigQuery.

## Evidence and limitations

The audit and investigation tool was available to all Workspace customers, while the security investigation tool and BigQuery exports were limited to specified editions with different eligibility lists. Cloud Identity Premium was listed for the security investigation tool but not for exports. End users required no action.

[Source](https://workspaceupdates.googleblog.com/2025/06/data-migration-log-events-admin-console.html)
