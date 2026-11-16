---
article_id: ac5a12f429360e1a47d4
source_content_hash: 4719ca5ebec45aa95bba1f864de7137f9eba5cb4272b56322604c6c432c326ba
source_summary_hash: 6005cc85aee87aae5f3c1d8e4f71f463d7f93f49fddf7153009db3b94907e1fb
generated_at: '2026-11-16T11:31:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This allows super admins to programmatically manage and fully automate
  the entire lifecycle of their DLP policies
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:45+00:00'
  input_hash: 3c69c778e3c5776fa0a7a905c7ca4c5615e11bc792a0ac6068c666962e96ff52
---

# Workspace Policy API adds mutation endpoints for DLP policies

The blog introduced Create, Update, and Delete endpoints for data loss prevention (DLP) rules and detectors alongside the Workspace Policy API's existing read-only Get and List capabilities, allowing super administrators to programmatically manage policies from creation through real-time activation and deactivation. This release exposed capabilities already supported in the Admin console through the API; the article also explained that DLP rules can cover content in Drive, Gmail, Chat, and Chrome, triggering alerts or protective actions such as blocking when violations are detected.

## Practical use

Provides an automation entry point for creating, adjusting, and deleting DLP policies in bulk. Administrators can also use the GAM support described in the announcement to incorporate policy management into existing tool workflows.

## Evidence and limitations

Calls require super administrator privileges, and this was an administrator-only API update rather than a new detection capability or validation of leak-prevention effectiveness. The announcement listed all Workspace customers and Workspace Individual subscribers as eligible, but the body did not detail DLP licensing requirements for each service.

[Source](https://workspaceupdates.googleblog.com/2026/06/introducing-workspace-policy-api-mutate-endpoints-for-DLP.html)
