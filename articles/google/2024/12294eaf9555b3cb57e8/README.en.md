# Third-Party Apps Can Be Configured by Selected API Scopes

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-03

The feature, previously available in open beta, is now generally available. Administrators can restrict third-party apps to selected OAuth 2.0 scopes for Google APIs such as Drive or Gmail, preventing an app from gaining additional access without administrator consent even if it requests new scopes later. This limits data access to what administrators consider necessary.

## Practical use

Administrators can configure app access in the Admin console under Security > API Controls > App Access Controls. The feature is available to all Google Workspace customers and Cloud Identity Free and Premium customers.

## Evidence and limitations

The feature governs requested API scopes; it does not establish an app’s overall security, data-handling practices, or business outcomes. The blog also says gradual rollout visibility could take up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/12/configure-third-party-apps-by-select-api-scopes-general-availability.html)
