# New OAuth Support in Google Apps APIs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2010.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2010-09-27

The blog explains that previously Google Apps administrators had to sign API requests with username and password (ClientLogin), and that Google Apps now supports OAuth authorization on Google Apps APIs. OAuth tokens can be scoped and set to expire, making them more secure and customizable—for example, a token for the Email Migration API could not access the Provisioning API—and OAuth is an open standard. The APIs supporting OAuth at the time were Provisioning, Email Migration, Admin Settings, Calendar Resource, Email Settings and Audit APIs, available to Premier, Education Edition and Google Apps for Government in US English.

## Practical use

Administrators and developers can create scope-limited tokens for scripts under OAuth, reducing credential exposure risk and replacing the username/password ClientLogin model.

## Evidence and limitations

A September 2010 official update listing only the six APIs supported at the time; the post does not address other APIs or later expansions.

[Source](https://workspaceupdates.googleblog.com/2010/09/new-oauth-support-in-google-apps-apis.html)
