# Gmail uses COOP to restrict cross-site search attacks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-20

The blog announced plans for Gmail to enable Cross-Origin Opener Policy (COOP), isolating untrusted origins and preventing attackers from obtaining Gmail window handles to protect against handle-dependent cross-site search side-channel attacks and make cache probing harder. Websites and extensions accessing Gmail popup properties, invoking window functions, or reading the opener might need code changes using extension APIs or independent logic. Enforcement was scheduled to begin on January 20, 2026, with rollout potentially taking longer than 15 days.

## Practical use

This helps website and browser extension developers identify dependencies on Gmail window interactions and plan compatibility changes using chrome.tabs or messaging APIs.

## Evidence and limitations

Administrators and end users needed no action and had no corresponding settings. The source described protection mechanisms and migration requirements without measuring attack success rates; it characterized cache probing as weakened rather than completely eliminated.

[Source](https://workspaceupdates.googleblog.com/2025/10/protecting-gmail-users-from-xs-search.html)
