# Updated Google Apps Connector for BlackBerry Enterprise Server

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2011.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2011-05-10

The blog announces version 3.2.25 of the Google Apps Connector for BlackBerry Enterprise Server, adding support for Gmail’s “Send As” functionality on BlackBerry devices using the connector. To enable it, users must download the newest version and create a DWORD key named SendAsEnabled with value 1 under HKCU\Software\Google\Google Apps Sync\EmailSync. The blog also states that support for BlackBerry Enterprise Server 4.1.7 MR 3 would end on July 2 and recommends planning an upgrade to 5.0.2.

## Practical use

Useful for Google Apps administrators who need users to specify a Gmail “Send As” username on BlackBerry devices and need to plan the stated server upgrade.

## Evidence and limitations

The source does not describe security effects, device compatibility, failure handling, or actual upgrade outcomes. The July 2 support end notice gives no year and applies only to the historical versions described in the blog.

[Source](https://workspaceupdates.googleblog.com/2011/05/updated-version-of-google-apps_10.html)
