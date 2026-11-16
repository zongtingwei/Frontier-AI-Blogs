# New Port for Google Meet Media and TLS Support for Meet on Mobile

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-14

Google Meet on mobile added SRTP in TLS to improve compatibility and help provide higher-quality video meetings. Meet also introduced UDP port 3478 for media delivery, while existing ports 19302–19309 remained available. Admins may need to configure ports and fixed IP ranges; if port 3478 is blocked, Meet falls back to the older ports.

## Practical use

Useful for network administrators configuring firewalls, DPI, and allowlists to improve media connectivity for mobile Meet.

## Evidence and limitations

TLS media support was available at the time, while port 3478 used an extended rollout beginning April 26, 2022 and potentially lasting more than 15 days. The post describes network support and does not guarantee meeting quality in every environment.

[Source](https://workspaceupdates.googleblog.com/2022/04/new-port-for-google-meet-media-tls-support-mobile.html)
