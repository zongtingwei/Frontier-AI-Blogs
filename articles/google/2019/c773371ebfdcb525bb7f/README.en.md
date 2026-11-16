# Turning off less secure app access to G Suite accounts

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-16

Google originally planned a two-stage limit on less secure apps (LSAs) — non-Google apps accessing G Suite accounts with only a username and password: after June 15, 2020, first-time LSA connections would be blocked (covering CalDAV, CardDAV, IMAP, and Exchange ActiveSync), and after February 15, 2021, LSA access would be turned off for all G Suite accounts. Google cited hijacking risk from password-only access and recommended OAuth-based apps, with migration guidance for Outlook, Thunderbird, iOS/macOS mail and calendar, CardDAV contact sync, MDM configuration, and scanners.

## Practical use

Admins and developers can use the listed per-scenario migration steps (email, calendar, contacts, MDM, scanners) to plan deprecation of password-only apps; developers should update apps to OAuth 2.0.

## Evidence and limitations

Important: on March 30, 2020, Google announced the turn-off described here was suspended until further notice; a September 29, 2023 update pointed to a separate announcement for the latest timeline. The staged dates are the original plan, not confirmed execution dates.

[Source](https://workspaceupdates.googleblog.com/2019/12/less-secure-apps-oauth-google-username-password-incorrect.html)
