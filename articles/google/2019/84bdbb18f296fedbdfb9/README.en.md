# New ways to manage language settings via the Gmail API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-05-01

The blog announces new Gmail API methods for managing users' language settings: apps can get and update a user's Gmail display language within one API, for any user. These replace the update language settings method in the Admin SDK's Email Settings API, which was soon to be unavailable.

## Practical use

Admins and developers configuring Gmail accounts during migrations or onboarding can ensure correct display languages per account and tailor applications to the user's current language; a detailed migration guide from the Email Settings API is provided.

## Evidence and limitations

The features were already available for all domains and all G Suite editions, but OFF by default and enabled at the user level; the old Email Settings API was slated for shutdown.

[Source](https://workspaceupdates.googleblog.com/2019/05/new-ways-to-manage-language-settings-gmail.html)
