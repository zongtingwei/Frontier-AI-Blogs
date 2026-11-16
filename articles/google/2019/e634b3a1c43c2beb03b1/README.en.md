# Managing Apps Accessing G Suite Data with New App Access Control

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-20

Google introduced app access control in the G Suite Admin console, replacing the API Permissions feature, to help admins find, assess, and control third-party and domain-owned apps using OAuth2 to access G Suite data. Admins can view app details (developer support email, privacy policy, terms), verify trusted status, set trust or limits, and restrict access to API scopes for services such as Gmail and Drive.

## Practical use

Provides admins a concrete path (Admin Console > Security > App Access Control) to audit apps users have approved and reduce company data risk.

## Evidence and limitations

The feature does not cover domain-wide delegation and service accounts, which remain managed via the Manage API Client Access page; it is on by default for all G Suite domains, with gradual rollout starting November 21, 2019 (1-15 days).

[Source](https://workspaceupdates.googleblog.com/2019/11/manage-app-access-gsuite-data.html)
