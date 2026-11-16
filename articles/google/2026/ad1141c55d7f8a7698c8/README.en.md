# Google Meet hardware adds video calling controls and a default enrollment policy

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-11

The blog introduced a device-level video calling toggle in the Admin console for Meet hardware and separated Calendar into its own setting; admins could also define the initial calling state for newly enrolled devices, with ON remaining the default. The feature supported two-stage deployment: installers with enrollment privileges could register devices with calling disabled, and admins with device management privileges could enable it later in a secure environment; newly enrolled devices with calling disabled would display their serial number or name and a short URL.

## Practical use

Useful for large-scale or third-party hardware installations that need to separate device enrollment from permission to join meetings.

## Evidence and limitations

The feature was intended for all Workspace customers with Meet hardware, with a gradual rollout starting February 11, 2026, and visibility taking up to 15 days. The source provided no security effectiveness testing, and calling remained enabled by default for new devices unless admins configured a different policy.

[Source](https://workspaceupdates.googleblog.com/2026/02/control-if-new-meet-hardware-join-calls.html)
