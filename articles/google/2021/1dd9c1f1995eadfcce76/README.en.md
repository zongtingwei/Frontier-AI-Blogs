# New setting can block third-party API access to Workspace data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-04-08

The blog introduces a setting that blocks all third-party API access to Google Workspace and end-user data. When enabled, all OAuth 2.0 scopes are denied, users cannot use Workspace accounts to sign in to third-party apps or websites, and unauthorized apps produce an authorization error.

## Practical use

Admins can block third-party applications that do not meet security policy requirements, reducing requests for sensitive information such as login or email scopes.

## Evidence and limitations

The feature is off by default and may disrupt legitimate integrations and account sign-ins. The blog says it was available at that time to all Workspace and G Suite Basic and Business customers.

[Source](https://workspaceupdates.googleblog.com/2021/04/restrict-third-party-api-access-to-sensitive-data-with-new-admin-setting.html)
