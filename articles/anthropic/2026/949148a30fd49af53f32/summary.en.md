---
article_id: 949148a30fd49af53f32
source_content_hash: 5a25f3d489c7baa3dbdda2726eaa2be02c9e7b8de565aa112cbfb0bfc44f05a6
source_summary_hash: 7840baf272f397b6b8c686144f18e52fd9227a963a619ab4c6827e58c55a0557
generated_at: '2026-11-13T10:47:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Agent identity replaces the question “what can this user do?” with
  “what can this agent
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 2386f97e5e319639d5c407c7554c2253a4e1e03544b7e499860fa74f1d0fbb17
---

# Agent identity in Claude Tag: a new access model for autonomous, team-wide AI

Claude Tag's agent identity gives Claude in shared channels an admin-configured standalone account, with permissions determined by workspace baselines and channel configuration rather than the requesting user's own permissions. Private channels get distinct identities while public channels share a workspace identity, and channel members may access resources via Claude that they lack direct permissions for. The article also covers credential injection, network allowlists, and audit mechanisms; direct messages use personal accounts, while just-in-time authorization and user-permission overlay checks are future plans.

## Practical use

Helps administrators understand the relationship between channel membership and agent resource permissions, and configure access scope, isolate sensitive channels, and review operation logs accordingly.

## Evidence and limitations

This is an official architecture description without independent security validation; channel permissions are not the requester's permissions, and user-level overlay checks were planned, not existing protections.

[Source](https://claude.com/resources/articles/agent-identity-access-model)
