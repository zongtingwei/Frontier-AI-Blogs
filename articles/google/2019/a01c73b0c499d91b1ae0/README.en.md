# New Android Management Client for Devices Registered After September 16, 2019

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-16

Google began a staged rollout of Android Management API, with newly registered eligible devices using Android Device Policy instead of Google Apps Device Policy. Eligibility includes Android M or later, support for work profiles and company-owned fully managed mode, and advanced mobile device management on the user account; previously enrolled devices were unaffected. New capabilities include zero-touch enrollment, always-on VPN, lock-screen controls, and blocking CTS-incompliant devices, while device-admin mode, some Work Profile setup options, and account wipe for company-owned fully managed devices were removed; wipe behavior for fully managed devices also changed.

## Practical use

Administrators can prepare new-device enrollment, user communications, and legacy-system migration while checking which management client controls each device.

## Evidence and limitations

The rollout could take several months, with primary administrators notified about three weeks before domain impact. Some migration paths require a factory reset and re-registration, and the post does not specify an automatic migration date for existing devices.

[Source](https://workspaceupdates.googleblog.com/2019/09/new-android-device-management-client-policy-API.html)
