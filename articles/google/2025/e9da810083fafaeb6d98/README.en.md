# HTTP Google Workspace Add-ons Introduce Granular OAuth Consent

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-06

The blog introduces granular OAuth consent for Workspace add-ons built with HTTP endpoints, allowing users to grant individual scopes according to the apps they use; add-ons might request consent again when users access unauthorized functionality, permissions are added, or access has been revoked. The announcement required newly built add-ons after May 27, 2025, to support granular consent and existing add-ons to comply by December 1; rollout began on May 6 and was expected to finish by May 31.

## Practical use

Provides developers with an adaptation timeline and helps design feature access under partial authorization and subsequent requests for additional permissions.

## Evidence and limitations

At the time, the update excluded initial installation by administrators, permission updates through the Admin Console, and Workspace add-ons built in Apps Script. The new screen applied only to new OAuth grants, leaving existing grants unaffected, and administrator controls were unchanged.

[Source](https://workspaceupdates.googleblog.com/2025/05/granular-oauth-consent-in-http-google-workspace-add-ons.html)
