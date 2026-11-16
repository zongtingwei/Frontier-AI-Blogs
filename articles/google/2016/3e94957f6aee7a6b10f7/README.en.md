# Gmail Gradually Disabling SSLv3 and RC4 for IMAP/POP Mail Clients After June 16, 2016

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-06-06

The blog describes that, following the SMTP deprecation, Gmail IMAP/POP would gradually stop supporting SSLv3 and RC4 connections after June 16, 2016, with full restriction potentially taking longer than 30 days. Most mail clients already favor modern TLS connections, so the majority of users are unaffected; clients that only support SSLv3 and RC4 need updating to recommended TLS configurations, and users on outdated clients may see connection errors for short periods. Google also planned to deprecate SSLv3 and RC4 across all of Google over time.

## Practical use

Alerts admins relying on IMAP/POP to audit mail client encryption configurations and upgrade to recommended TLS standards to avoid connection disruptions after rollout.

## Evidence and limitations

Content reflects a 2016 official launch on gradual rollout (potentially longer than 30 days); it affects only clients using SSLv3/RC4 to connect via IMAP/POP; admin action is required only for domains using insecure connections.

[Source](https://workspaceupdates.googleblog.com/2016/06/gradually-disabling-support-for-sslv3.html)
