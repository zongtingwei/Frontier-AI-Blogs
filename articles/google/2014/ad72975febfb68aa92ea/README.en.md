# New “User Security Management” Privilege for Delegated Admins

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2014.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2014-07-17

The blog introduces a new privilege called “User Security Management.” For a specific user, delegated admins can enforce or disable two-step verification, disable the Login Challenge for 10 minutes, retrieve or revoke application-specific passwords, and retrieve or revoke 3-legged OAuth (3LO) tokens. Delegated admins who already had the Users privilege and could disable two-step verification automatically receive this privilege; new custom roles can select either privilege or both.

## Practical use

It lets organizations delegate selected user-security actions to non-super admins without granting full super-admin access.

## Evidence and limitations

This is an official report about Google Apps administration at the time. It lists Rapid release and Scheduled release, without describing additional edition differences.

[Source](https://workspaceupdates.googleblog.com/2014/07/new-user-security-management-privilege_17.html)
