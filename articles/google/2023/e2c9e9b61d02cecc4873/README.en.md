# Google Workspace timeline for winding down Less Secure Apps and Google Sync

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-09-29

The blog announces that Google Workspace will end support for third-party apps signing in with only a username and password (Less Secure Apps, LSA) and will sunset Google Sync, requiring OAuth instead. Per the official report: LSA access is turned off in two stages—LSA settings are removed from the Admin console starting June 15, 2024, with enabled users able to continue until September 30, 2024, after which password-only CalDAV, CardDAV, IMAP, and POP access is disabled for all accounts. Google Sync blocks new users starting June 15, 2024, and existing users starting September 30, 2024. Later updates show the rollout was paused multiple times, and the April 29, 2025 update states LSA support ends May 1, 2025.

## Practical use

Admins can use this to plan migration of users and devices (scanners, mail clients, calendar/contacts apps) to OAuth or app passwords before sign-in breaks.

## Evidence and limitations

Dates must be distinguished: the final LSA disablement was postponed several times, set to May 1, 2025 by the April 29, 2025 update, and applies only to LSA; existing Google Sync users still lose access September 30, 2024. Personal accounts only lose the IMAP toggle—IMAP stays enabled over OAuth with no action required.

[Source](https://workspaceupdates.googleblog.com/2023/09/winding-down-google-sync-and-less-secure-apps-support.html)
