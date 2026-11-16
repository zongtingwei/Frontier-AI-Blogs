# Securing corporate data on employee iOS devices with managed apps

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-14

The blog announced that domains with advanced mobile device management enabled could designate iOS apps as “managed”: preventing data backup to iCloud, blocking unmanaged apps from opening managed app files, and optionally auto-removing the app when the MDM profile is removed. Users confirm via the Google Device Policy app; after 12 hours without action they get another notification, and after 24 hours they lose access to corporate data anywhere on the device. Managed status affects both personal and corporate data in the app.

## Practical use

Lets admins configure the managed option when whitelisting iOS apps and understand the notification timeline (12/24 hours) and access consequences.

## Evidence and limitations

A 2018 announcement for domains with advanced MDM, with extended rollout (potentially over 15 days); making a managed app unmanaged requires users to first remove the Device Policy Payload Profile.

[Source](https://workspaceupdates.googleblog.com/2018/08/secure-corporate-data-on-employee-ios-devices-with-google.html)
