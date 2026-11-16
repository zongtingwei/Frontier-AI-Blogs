# Available in Open Beta: Prevent Sensitive Changes by Locking Groups

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-10

The blog announces that admins can label a Google Group as "Locked," heavily restricting changes to group attributes (such as name and email address) and memberships. This helps admins who sync groups from external sources, such as Entra ID, and want to prevent desynchronization or restrict changes to sensitive groups. Once locked, only Super Admins, Group Admins, and Group Editors with a "Locked Groups" condition can modify the name, description, email, aliases, labels, memberships, roles, delete the group, or set membership expiry; posting, member visibility, and moderation settings are unaffected. The feature began a gradual rollout on December 10, 2024 and, as open beta, requires no additional sign-up.

## Practical use

Admins can lock groups synced with external identity systems or sensitive groups to prevent manual changes from breaking synchronization, and can manage locked groups through the Cloud Identity Groups API (beta).

## Evidence and limitations

The feature is limited to Enterprise Standard and Plus, Enterprise Essentials Plus, Education Standard and Plus, and Cloud Identity Premium customers; locking does not affect access and content moderation settings or member removals due to existing expiry.

[Source](https://workspaceupdates.googleblog.com/2024/12/locked-groups-open-beta.html)
