# Published Google Editor add-ons to support granular OAuth consent

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-11

The blog announced that granular OAuth consent would expand to published Editor add-ons powered by Apps Script, allowing users to approve only selected permissions, such as access to Sheets but not Forms. Developers could use ScriptApp and AuthorizationInfo to inspect granted permissions and stop execution early when required permissions were missing; the latest update rescheduled the rollout for the second week of December 2025, with visibility potentially taking longer than 15 days.

## Practical use

Users could select permissions according to their intended use, while add-on developers could review and test execution under partial consent to prevent scripts from continuing without required permissions.

## Evidence and limitations

The new screen applies only to new OAuth scope grants, including renewed consent after grants expire; existing grants remain unaffected. The source lists all Google Workspace customers and Workspace Individual subscribers as eligible, with no administrator control; the latest rollout date is a plan and does not establish that deployment was completed.

[Source](https://workspaceupdates.googleblog.com/2025/08/granular-oauth-consent-in-google-apps.html)
