# Export All G Suite Data in One Step

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-11

G Suite introduced Data Export, allowing super administrators to export data for all users from core services such as Gmail, Google Contacts, and Google Docs. After completion, administrators receive an email linking to an archive in Google Cloud Storage, where the data can be downloaded in several formats and remains available for 30 days. Requests require a super administrator account created more than 30 days earlier and 2-step verification; other domain administrators are notified and the event is recorded in audit logs. Domains with more than 1,000 users have the feature disabled by default and must contact Google Cloud Support to enable it temporarily.

## Practical use

Useful for organization-wide migration, compliance archiving, disaster recovery, or centralized backup of G Suite data.

## Evidence and limitations

Only super administrators can initiate and access the organization archive. Domains with more than 1,000 users must contact Google Cloud Support to enable the feature temporarily, and archives are permanently deleted after 30 days. The post describes the G Suite feature and rollout conditions at that time.

[Source](https://workspaceupdates.googleblog.com/2018/05/export-all-your-g-suite-data-in-one-step.html)
