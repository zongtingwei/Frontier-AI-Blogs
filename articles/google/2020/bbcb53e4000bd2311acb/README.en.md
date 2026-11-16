# Changing Default Scope for Service Settings Delegated Admins

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-02-03

G Suite changed the default scope for delegated admins with the Service Settings privilege: previously, assigning this privilege also checked the Security Center privilege by default; now Security Center must be granted specifically. Some delegated admins may consequently lose security center access, and a Super Admin can re-grant it at Admin console > Admin roles. Full rollout began February 3, 2020, with no impact on end users.

## Practical use

Domain admins can use this to diagnose delegated admins losing security center access and re-grant the Security Center privilege as needed.

## Evidence and limitations

The change affects only delegated admins holding the Service Settings privilege; the post describes the February 2020 change in default behavior.

[Source](https://workspaceupdates.googleblog.com/2020/02/security-center-delegated-admin-service-settings.html)
