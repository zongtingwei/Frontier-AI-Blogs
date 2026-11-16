# Admin visibility and control for Drive File Stream in device management

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-10

Announced at Google Cloud Next '19, the blog describes integrating Drive File Stream controls into Google's device management interface. Admins can see Drive File Stream status on devices (offline cache size, software version, last sync time, etc.), restrict use to company-owned devices, and remotely block a device and wipe its account-specific offline cache if lost or no longer authorized.

## Practical use

Admins can view and manage Drive File Stream information in the Devices section of the Admin console, configure manual device approvals, or block and wipe cache with a few clicks when a device is lost or no longer permitted.

## Evidence and limitations

Admin-facing only; the company-owned-device restriction was not yet available at announcement (a July 2019 update said it was still in development; a December 2019 update said it became available); by default devices can use Drive File Stream without approval, and the restriction setting is OFF by default.

[Source](https://workspaceupdates.googleblog.com/2019/04/control-drive-file-stream-wipe-cache.html)
