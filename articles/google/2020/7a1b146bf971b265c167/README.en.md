# Use Group-Based Controls for LDAP Client Access Permissions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-08

The blog announces that admins can now configure access permissions for an LDAP client by group, whereas controls were previously only available at the organizational unit (OU) level. LDAP clients are part of the secure LDAP service, which lets users access traditional LDAP-based apps and IT infrastructure with their G Suite credentials; the new feature allows or prevents specific groups of users from signing in to an application.

## Practical use

Admins can add group-based controls to existing or newly configured LDAP clients to ensure only appropriate users access specific applications, achieving finer-grained permissions than OU-level control.

## Evidence and limitations

The feature applied only to the premium editions listed at the time (G Suite Enterprise, Education editions, Cloud Identity Premium), not to Basic, Business, Nonprofits, or Cloud Identity Free; rollout began gradually on June 9, 2020.

[Source](https://workspaceupdates.googleblog.com/2020/06/use-group-controls-for-ldap-clients.html)
