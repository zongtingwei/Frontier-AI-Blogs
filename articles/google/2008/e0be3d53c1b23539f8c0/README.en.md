# AuthSub Enabled for Google Apps Accounts

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2008.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2008-04-14

AuthSub was an authentication proxy service bundled with the Google Data APIs. It allowed users to give third-party applications secure access to Google Apps service data without giving those applications their usernames and passwords; developers were directed to the AuthSub documentation for enabling it in web applications.

## Practical use

It was intended for web applications that needed Google Apps data access without directly collecting users’ passwords.

## Evidence and limitations

The blog does not specify authorization scopes, token lifetimes, revocation procedures, or detailed security configuration; it only describes the AuthSub integration available at that time.

[Source](https://workspaceupdates.googleblog.com/2008/04/authsub-enabled-for-google-apps.html)
