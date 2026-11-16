# Google Chat expands granular OAuth consent to all Apps Script app types

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-21

The blog announced that granular OAuth consent would expand to all Chat apps using Apps Script, beyond those built as Workspace add-ons, starting January 20, 2026, with a gradual rollout taking up to 15 days. OAuth authorization is required when an app accesses user data or acts on a user's behalf, and the new screen lets users select the specific data an app can access; developers were directed to documentation on handling granular consent.

## Practical use

Useful for reviewing how Chat apps handle selective user consent and adapting authorization flows and related implementation.

## Evidence and limitations

The new screen applies only to new OAuth scope grants; existing grants are unaffected, and users of previously authorized apps need take no action. There is no administrator control for the feature.

[Source](https://workspaceupdates.googleblog.com/2026/01/granular-oauth-consent-google-chat-apps.html)
