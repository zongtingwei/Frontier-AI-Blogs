# Cloud Identity Groups API beta enables programmatic group management

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-08-20

The blog introduces the Cloud Identity Groups API beta for creating and deleting Google Groups, reading and updating group metadata, adding or removing members, and changing member roles. Unlike the earlier Admin SDK approach, which was limited to domain administrators, the new API also lets non-admins manage groups within their permitted scope, while groups remain manageable through the web UI, Admin console, or API.

## Practical use

Useful for integrating group creation, membership synchronization, and role changes into business systems without granting full administrator permissions for a narrowly defined task.

## Evidence and limitations

The feature was in beta, and operations remained limited by the caller’s permissions and group scope. The blog provides no performance, quota, or migration-compatibility data.

[Source](https://workspaceupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html)
