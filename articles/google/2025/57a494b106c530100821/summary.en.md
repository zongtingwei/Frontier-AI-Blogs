---
article_id: 57a494b106c530100821
source_content_hash: 69f90a7092b6b9d4cb60cd23e7dc8d3717f0d598e429de229f974d6c99fcb09b
source_summary_hash: 7c6f6dab2d8f4a9ac32060f1ecdf243e74303347f9f5260d1a4eeb8e515bd003
generated_at: '2026-11-16T11:33:57+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This will allow users to provide partial OAuth consent when authorizing
  new applications built on these platforms.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:59+00:00'
  input_hash: ab22c652761fa76217f320c8b7d03d2184158beab74a67fbaf28107758d70259
---

# Granular OAuth consent expands to published Apps Script web apps and Workspace add-ons

The blog announced that scope-by-scope OAuth consent would expand to published web apps and Workspace add-ons powered by Apps Script, including Chat apps built as add-ons. Users could grant only some requested permissions, while developers could use ScriptApp and AuthorizationInfo to check granted scopes and stop execution when permissions were missing; an extended rollout was scheduled to start on January 7, 2026, potentially taking longer than 15 days.

## Practical use

Provides specific interfaces and testing directions for developers adapting to partial consent, helping applications implement explicit safeguards when permissions are insufficient.

## Evidence and limitations

The new screen applies only to new OAuth scope grants, including renewed consent after grants expire; existing grants are unaffected. The announcement covered all Workspace customers and Individual subscribers with no administrator control, and the rollout schedule does not establish that deployment was completed.

[Source](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html)
