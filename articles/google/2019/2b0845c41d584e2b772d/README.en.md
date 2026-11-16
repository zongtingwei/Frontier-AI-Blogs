# Consolidated Google Groups Audit Logs in G Suite and GCP

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-05-23

The blog announced two changes: a new consolidated groups_enterprise log in the G Suite Admin SDK Reports API covering group and membership changes across all products and APIs (previously split across the groups and admin logs), and the addition of Google Groups information to Cloud Audit Logs in Stackdriver, an opt-in feature that does not change log visibility in the G Suite Admin console.

## Practical use

Admins can use the unified groups_enterprise log to streamline group administration and access monitoring; GCP customers can see group information in Cloud Audit Logs to strengthen security and audit transparency when granting access to GCP resources via IAM policies.

## Evidence and limitations

GCP Cloud Audit Logging is OFF by default and must be enabled under Legal & Compliance sharing options in the admin console; the groups_enterprise log was available via API at the time, with Admin console availability planned for the future.

[Source](https://workspaceupdates.googleblog.com/2019/05/google-groups-audit-logs-adminsdk-gcp-api.html)
