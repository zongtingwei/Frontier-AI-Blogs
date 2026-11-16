# Sync Azure Active Directory Users and Groups with Directory Sync

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-26

Google Workspace administrators can use Directory Sync to synchronize users and groups from Azure Active Directory into the Google Cloud Directory, as an alternative to Google Cloud Directory Sync without managing on-premises hardware and deployments. The feature was in open beta with no sign-up required; each administrator could add up to one Azure Directory connection, and Microsoft Azure Active Directory required Global Administrator privileges.

## Practical use

This can help organizations synchronize identity and group data from Azure into Workspace while reducing maintenance of local synchronization infrastructure. Administrators can also delegate management through the new Directory Sync administrator role.

## Evidence and limitations

The blog describes an open beta and says organizations should review its features to determine suitability. Each administrator can add at most one Azure Directory connection, and Azure requires Global Administrator privileges; full rollout to Rapid Release and Scheduled Release domains was expected to take 1–3 days. There was no end-user impact.

[Source](https://workspaceupdates.googleblog.com/2023/07/sync-azure-active-directory-users-groups-using-directory-sync.html)
