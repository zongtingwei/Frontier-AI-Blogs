# Google Groups locking becomes generally available to restrict sensitive changes

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-30

The blog announced general availability of the Google Groups “Locked” label, which restricts changes to group names, email addresses, memberships, and roles to help administrators reduce inconsistencies when synchronizing groups through external systems such as Entra ID. Locking restricts end users, including group owners and managers, by default, while designated administrators can still make changes; administrators can further restrict permissions through conditional Group Editor roles and lock groups through the Admin console or Cloud Identity Groups API.

## Practical use

Useful for planning change permissions for groups synchronized with external identity systems and for sensitive groups, distinguishing ordinary group administration from administration of locked groups.

## Evidence and limitations

Locking does not affect access or content moderation settings or prevent membership removals under existing expiry rules. At the time, availability covered Enterprise Standard and Plus, Enterprise Essentials Plus, Education Standard and Plus, and Cloud Identity Premium.

[Source](https://workspaceupdates.googleblog.com/2025/06/locked-google-groups-generally-available.html)
