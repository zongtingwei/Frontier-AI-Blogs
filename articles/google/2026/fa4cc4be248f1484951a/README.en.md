# Updated Windows Local Administrator Access Controls in Google Endpoint Management

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-17

The blog describes updated administrative privilege settings for Windows 10 and Windows 11 devices managed by Google Endpoint Management, simplifying configuration and providing more flexibility when managing specific Workspace users while preserving local administrator access. The previous “Replace” behavior removed all existing members of the local administrators group before adding the newly requested members; the post stated that the update was available at the time but did not explain the precise behavior of the new options.

## Practical use

It can inform a review of whether device permission policies need to preserve existing local administrators and guide subsequent configuration changes using the management documentation.

## Evidence and limitations

The body does not detail the specific modes replacing “Replace” or migration behavior. Listed editions were Business Plus, Enterprise Standard/Plus, Enterprise Essentials/Essentials Plus, Frontline Starter/Standard/Plus, Cloud Identity Premium, Education Standard/Plus, and the Endpoint Education add-on; there was no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2026/02/improvements-to-local-controls-Windows-devices.html)
