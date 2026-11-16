# Upgrade the Google Drive Plug-in for Microsoft Office

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-14

The blog introduces a new authentication flow for the Google Drive plug-in for Microsoft Office: users must authenticate through the system default browser rather than an embedded web-view. Plug-ins would update automatically; if Google Update was disabled or automatic updates were unavailable, administrators had to deploy version 1.7.17.0 and upgrade before April 20, 2017, after which older versions could no longer sign in.

## Practical use

Administrators could use this notice to check automatic-update policies, deploy version 1.7.17.0, and prevent Office users from losing access to Google Drive file operations because of an obsolete plug-in.

## Evidence and limitations

The versions and deadline are historical information from 2017. The rollout used gradual visibility over one to three days. The change applied to all G Suite editions, but environments that blocked automatic updates required administrator action.

[Source](https://workspaceupdates.googleblog.com/2017/03/upgrade-your-google-drive-plug-in-for.html)
