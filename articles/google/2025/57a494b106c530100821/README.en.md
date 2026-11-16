# Granular OAuth consent expands to published Apps Script web apps and Workspace add-ons

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-24

The blog announced that scope-by-scope OAuth consent would expand to published web apps and Workspace add-ons powered by Apps Script, including Chat apps built as add-ons. Users could grant only some requested permissions, while developers could use ScriptApp and AuthorizationInfo to check granted scopes and stop execution when permissions were missing; an extended rollout was scheduled to start on January 7, 2026, potentially taking longer than 15 days.

## Practical use

Provides specific interfaces and testing directions for developers adapting to partial consent, helping applications implement explicit safeguards when permissions are insufficient.

## Evidence and limitations

The new screen applies only to new OAuth scope grants, including renewed consent after grants expire; existing grants are unaffected. The announcement covered all Workspace customers and Individual subscribers with no administrator control, and the rollout schedule does not establish that deployment was completed.

[Source](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html)
