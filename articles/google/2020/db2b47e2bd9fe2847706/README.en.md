# Service Accounts Can Use Google Groups APIs Without Domain-Wide Delegation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-08-27

The blog announced that service accounts could directly access the Groups APIs without domain-wide delegation or administrator impersonation. Admins could assign an administrator role through the Admin SDK Roles API or Admin console, then manage groups at the customer level through the Admin SDK Groups API and Cloud Identity Groups API. A service account could also manage groups through the Cloud Identity Groups API with a group owner or group manager role, where the manager role was non-administrative. Audit logs would accurately identify the service account as the actor.

## Practical use

Developers could use service accounts to automate group administration and connect business applications while reducing overly broad privileges and ambiguous audit records.

## Evidence and limitations

The service account still required appropriate role configuration. The announcement described G Suite-era API capabilities and did not mean every workflow required no additional permissions.

[Source](https://workspaceupdates.googleblog.com/2020/08/use-service-accounts-google-groups-without-domain-wide-delegation.html)
