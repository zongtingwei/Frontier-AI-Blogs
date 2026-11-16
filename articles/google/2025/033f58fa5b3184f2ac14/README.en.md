# Google Workspace Policy API reaches general availability with broader security auditing

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-20

The blog announced that the Policy API had moved from open beta to general availability, allowing super admins to programmatically read Workspace service-level settings and rules, with added auditing support for Calendar, Gmail, and 2-Step Verification settings. ScubaGoggles had released a version using the API to assess tenant configurations against CISA security configuration baselines, and the open-source management tool GAM also supported the interface.

## Practical use

It supports centralized security configuration inventories and automated baseline checks, reducing the need for administrators to inspect settings across multiple console pages.

## Evidence and limitations

It was available to all Google Workspace customers at the time, but use required super admin privileges. Configuring settings through the API remained a future release plan; comparison against configuration baselines does not establish system security, and the post provided no evaluation of protection against attacks.

[Source](https://workspaceupdates.googleblog.com/2025/02/policy-api-general-availability.html)
