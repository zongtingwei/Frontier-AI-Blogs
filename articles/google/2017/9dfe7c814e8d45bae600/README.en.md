# Protect Corporate Data on Compromised iOS Devices

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-12-13

Google Mobile Management added a setting to detect jailbroken iOS devices and prevent them from syncing corporate data. Administrators must enable it under Device Management > Advanced Settings > Security, and iOS Advanced Mobile Management must already be enabled; the setting is off by default. Devices also need the Google Device Policy app, which regularly checks jailbreak status and notifies users of the result.

## Practical use

This provides a mobile-device-management control to restrict access from jailbroken devices and reduce the risk of corporate-data synchronization.

## Evidence and limitations

It requires advanced iOS management and the Device Policy app; the blog describes the access-control capability but provides no measured security effect or false-positive data.

[Source](https://workspaceupdates.googleblog.com/2017/12/protect-corporate-data-on-compromised-ios-device.html)
