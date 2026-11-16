# External Directory Sharing Setting to Cover CardDAV and Contacts API v3

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-08-22

This blog announced that starting September 26, 2016, Google would extend the recently launched External Directory Sharing Admin console setting to the Google CardDAV API and Google Contacts API v3, which was already enforced in the Google People API. When the setting is “Only public data,” these APIs will no longer return domain data or return 403 forbidden errors; affected use cases include the iOS Mail and Contacts Global Address List, related Apps Scripts, and third-party Marketplace apps. Gmail, Drive, and Calendar apps on iOS, Google Apps Sync for Microsoft Outlook, Google Sync, and the Admin SDK are not affected.

## Practical use

Helps Google Apps admins assess the impact of the directory-sharing policy change on clients using CardDAV and Contacts API v3 (including mobile apps, scripts, and Marketplace apps), and manage the setting under Apps > Google Apps > Settings for Contacts > Advanced Settings.

## Evidence and limitations

A 2016 official Google Apps update announcement describing the setting's behavior and scope at that time; it does not reflect the current product state.

[Source](https://workspaceupdates.googleblog.com/2016/08/external-directory-sharing-controls-will-now-include-carddav-and-contacts-apis.html)
