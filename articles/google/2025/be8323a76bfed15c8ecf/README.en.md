# Granular OAuth Consent for Apps Script IDE

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-08

Google Apps Script’s OAuth consent screen now lets users authorize only a subset of the requested OAuth scopes. For example, a script requesting Sheets and Forms access can be limited to Sheets. New ScriptApp and AuthorizationInfo methods let developers inspect granted scopes; consent may be requested again for previously unauthorized code, newly required scopes, or revoked access.

## Practical use

Useful for reducing the data access granted to third-party scripts and for handling authorization state programmatically.

## Evidence and limitations

Granular consent is available only for scripts migrated to the V8 runtime and initially applies to Apps Script IDE executions. Existing grants are unchanged; other execution surfaces are planned for later rollout.

[Source](https://workspaceupdates.googleblog.com/2025/01/granular-oauth-consent-in-google-apps-script.html)
