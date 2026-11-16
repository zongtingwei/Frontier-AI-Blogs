# Directory Sync Beta: Cloud Synchronization for Users and Groups

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-27

Google launched a Directory Sync beta to synchronize Microsoft Active Directory user and group data with a Google Cloud directory. The cloud-based solution runs continuously on an automatic schedule, provides integrated reporting in the Admin console, supports multiple Active Directory sources, and reduces the need for on-premises sync software and exclusion rules. The initial beta supports only Active Directory users, groups, and a limited set of attributes.

## Practical use

Useful for administrators seeking cloud-based directory synchronization with less on-premises hardware and deployment maintenance, plus centralized filtering, searching, and alert configuration for reports.

## Evidence and limitations

The initial beta supports only Active Directory user and group synchronization with limited attributes; additional attributes, OU mapping, and more data types were future plans. If the LDAP server is on-premises or outside Google Cloud, Cloud VPN or Cloud Interconnect is required.

[Source](https://workspaceupdates.googleblog.com/2022/01/directory-sync-beta.html)
