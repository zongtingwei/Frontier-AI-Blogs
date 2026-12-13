---
article_id: 949148a30fd49af53f32
source_content_hash: 4255efac93ee671997a3e0c7984d2e65d5edfd874114e2ca902a173d5d5fc1fd
source_summary_hash: 7836d3cfd420cb34c588a6ec05f3ab3e2b04eeb10a6557a3dbfc0f895de9960c
generated_at: '2026-12-13T12:40:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a channel member without direct access to the repo can ask Claude
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:45+00:00'
  input_hash: ccac0b8f0be34a918ea7917ff4b272d21d20e9d7e274a0e61d7e1c87c3889b73
---

# Agent identity in Claude Tag: a new access model for autonomous, team-wide AI

This post describes Claude Tag's agent identity access model for multi-person collaboration: admins define a separate identity for Claude at the workspace level, permissions inherit per channel, and configurations like connectors, repository access, skills, and standing instructions can be overridden at the channel level. Private channels each get an independent identity, public channels share the workspace identity with memory and access respecting those boundaries, while DMs use the user's personal claude.ai account credentials. On security, credentials are stored separately with network egress allowlisting, and all routine tasks, memory writes, and network calls are audit-logged.

## Practical use

Helps admins understand how to shift permissions from per-user to per-channel, and how to start from a baseline configuration and gradually expand Claude's tool access based on audit records.

## Evidence and limitations

The content is official product description plus internal usage experience; the permission model details and future features (such as just-in-time credential granting) were plans at the time, and actual availability should be confirmed against official documentation.

[Source](https://claude.com/resources/articles/agent-identity-access-model)
