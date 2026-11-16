# Workspace Policy API adds mutation endpoints for DLP policies

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-08

The blog introduced Create, Update, and Delete endpoints for data loss prevention (DLP) rules and detectors alongside the Workspace Policy API's existing read-only Get and List capabilities, allowing super administrators to programmatically manage policies from creation through real-time activation and deactivation. This release exposed capabilities already supported in the Admin console through the API; the article also explained that DLP rules can cover content in Drive, Gmail, Chat, and Chrome, triggering alerts or protective actions such as blocking when violations are detected.

## Practical use

Provides an automation entry point for creating, adjusting, and deleting DLP policies in bulk. Administrators can also use the GAM support described in the announcement to incorporate policy management into existing tool workflows.

## Evidence and limitations

Calls require super administrator privileges, and this was an administrator-only API update rather than a new detection capability or validation of leak-prevention effectiveness. The announcement listed all Workspace customers and Workspace Individual subscribers as eligible, but the body did not detail DLP licensing requirements for each service.

[Source](https://workspaceupdates.googleblog.com/2026/06/introducing-workspace-policy-api-mutate-endpoints-for-DLP.html)
