# Google Meet hardware gains access to client-side encrypted meetings

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-02

The blog introduces joining client-side encrypted meetings from Google Meet room hardware: users select a meeting from the room agenda and authenticate on a phone or laptop, granting the room access only to that meeting. Rooms may belong to the host's organization or an invited participant's organization and need no separate invitation because access depends on the individual's identity; Google states that client-side encryption uses keys accessible only to participants, preventing Google servers and other service providers from decrypting call content.

## Practical use

Useful for planning room authentication workflows for client-side encrypted meetings and checking identity-service, key-management, and hardware-access requirements.

## Evidence and limitations

At the time, Meet client-side encryption was limited to Enterprise Plus, Education Standard, and Education Plus, while joining was supported on all Meet hardware. Administrators had to configure external identity and key services, and KACLS had to support delegate calls; no extra hardware configuration was required if client-side encryption was already configured.

[Source](https://workspaceupdates.googleblog.com/2025/07/join-client-side-encrypted-meetings-from-google-meet-hardware.html)
