---
article_id: 39968e577fb7e2c7172c
source_content_hash: 056ea611c4b719daa78339b473b4fdf78d1953a28f3d9e8615622b574d1e4be8
source_summary_hash: a0b1c0c501b1e66e20822ba9b58a791693caf9ab8ce96e2424ef09f413957065
generated_at: '2026-11-16T11:35:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This will allow users of these add-on types to provide partial OAuth
  consent when authorizing new add-ons.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:12+00:00'
  input_hash: e51a96a2d8f12a2e800f15f4dd2de4a47ceac54d30ede5692013ce34092b8a5c
---

# Published Google Editor add-ons to support granular OAuth consent

The blog announced that granular OAuth consent would expand to published Editor add-ons powered by Apps Script, allowing users to approve only selected permissions, such as access to Sheets but not Forms. Developers could use ScriptApp and AuthorizationInfo to inspect granted permissions and stop execution early when required permissions were missing; the latest update rescheduled the rollout for the second week of December 2025, with visibility potentially taking longer than 15 days.

## Practical use

Users could select permissions according to their intended use, while add-on developers could review and test execution under partial consent to prevent scripts from continuing without required permissions.

## Evidence and limitations

The new screen applies only to new OAuth scope grants, including renewed consent after grants expire; existing grants remain unaffected. The source lists all Google Workspace customers and Workspace Individual subscribers as eligible, with no administrator control; the latest rollout date is a plan and does not establish that deployment was completed.

[Source](https://workspaceupdates.googleblog.com/2025/08/granular-oauth-consent-in-google-apps.html)
