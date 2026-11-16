# Google Groups tightens internal and external classifications and changes API handling of external members

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-24

The blog described the rollout of stricter internal and external classifications in Google Groups, visual indicators of external members, changes to email display, and more granular controls over who could add external users. To avoid problems with synced groups, adding external members through Cloud Identity, the Admin SDK Directory API, or synchronization from a third-party identity provider would automatically update an internal group's settings to allow administrators to add external members; existing groups would be classified according to current membership without changing access.

## Practical use

Administrators could use the announcement to review group classifications, external-member permissions, and identity synchronization workflows, particularly the automatic adjustment of group settings during API operations.

## Evidence and limitations

The changes were intended for all Google Workspace customers at the time, with completion expected by July 1, 2026. Stricter classifications did not mean the APIs would block external-member additions; the source provided no quantitative evidence of fewer security incidents or improved privacy.

[Source](https://workspaceupdates.googleblog.com/2026/06/stricter-classifications-for-google-groups-to-enhance-data-security-and-privacy.html)
