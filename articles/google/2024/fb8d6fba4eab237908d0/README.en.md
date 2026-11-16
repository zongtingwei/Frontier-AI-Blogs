# External Users Can Securely Collaborate on Client-Side Encrypted Files

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-20

Google is expanding visitor sharing so external users can collaborate on client-side encrypted Drive, Docs, Sheets, and Slides files through PIN-based access. Encryption keys, identity verification, and user permissions continue to provide granular control; administrators must update their IdP/KACLS configurations to allow external participants and determine which third-party identity provider they can use.

## Practical use

Useful for organizations that need to collaborate with external partners on sensitive documents while retaining client-side encryption controls. Administrators can enable client-side encryption at the domain, organizational-unit, or group level.

## Evidence and limitations

The source lists availability only for Enterprise Plus, Education Standard, and Education Plus. External access depends on the required IdP/KACLS and identity-provider configuration, and the source does not describe additional collaboration restrictions.

[Source](https://workspaceupdates.googleblog.com/2024/06/external-users-can-collaborate-on-cse-files.html)
