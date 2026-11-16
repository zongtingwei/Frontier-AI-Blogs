# Enforce SSL on the Contacts APIs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2012.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2012-12-19

The blog announces that Google Apps administrators can enforce SSL connections for the Contacts APIs through a control-panel setting, adding protection against session hijacking and user impersonation. The setting affects the Contacts API, Domain Shared Contacts API, and Google Apps Profiles API; it was off by default, with a plan at the time to enable it gradually based on legacy application activity.

## Practical use

Useful for improving transport security for contacts-related APIs while checking compatibility with legacy contacts applications before enforcement.

## Evidence and limitations

The setting was off by default because some widely used legacy contacts applications did not support SSL. The planned later enablement was a statement of intent at the time, and the source does not report the actual outcome.

[Source](https://workspaceupdates.googleblog.com/2012/12/enforce-ssl-on-contacts-apis.html)
