---
article_id: a93dc6296b9743ac1eb2
source_content_hash: 40244869bd3b47fb1c04367547885e0a5b4451e4c9f6f905b07fae153257f2a3
source_summary_hash: ceb7d3b90c9adc78d5aa0fdf55dca37823ea476f3b8767d54a7b19ca71f44282
generated_at: '2026-11-16T11:35:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can now select which specific settings require multi-party approval.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:54+00:00'
  input_hash: 64c16c74474f425e365d31ee8ecc65396a8802794438289102801b7a41e1a276
---

# Workspace multi-party approval adds per-setting controls, channel separation, and delegated reviewers

The blog described more granular multi-party approval controls for sensitive administrator actions: administrators could select individual settings requiring approval and configure separate approval rules for supported API and Admin console actions. Super administrators could delegate reviewers through a new role; reviewers had to hold both reviewer and requester privileges for the relevant action, ensuring they were authorized to perform it themselves and addressing unauthorized or accidental changes through permission design.

## Practical use

Useful for designing two-person approval workflows based on action risk and checking reviewers’ actual execution privileges, avoiding approval authority without the underlying permission to perform the action.

## Evidence and limitations

The feature was off by default, and eligible customers needed at least two super administrator accounts. Availability covered Enterprise Standard and Plus, Education Standard and Plus, and Cloud Identity Premium. Extended rollout began June 27, 2025, with completion expected by the end of July; the source provided neither verification of actual completion nor quantified security outcomes.

[Source](https://workspaceupdates.googleblog.com/2025/06/more-granular-controls-for-multi-party-approvals-for-sensitive-admin-actions.html)
