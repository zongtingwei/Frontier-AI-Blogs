# Take Action by July 8, 2019, for Third-Party Apps Accessing Gmail Data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-06-12

The blog described new requirements for third-party apps that access Gmail data through G Suite APIs and OAuth2. After July 8, 2019, new users would be blocked from installing unverified apps unless administrators explicitly trusted them; users who installed them before that date could continue using them unless API access was further restricted.

## Practical use

Administrators can review unverified apps, decide which should remain available, and whitelist trusted apps through API Permissions in the Admin console to control Gmail-data access.

## Evidence and limitations

Trusting an app can allow access to restricted G Suite data within scopes consented to by users. Apps Script and App Maker apps created within the domain were excluded from this enforcement.

[Source](https://workspaceupdates.googleblog.com/2019/06/third-party-apps-gmail-data.html)
