---
article_id: 8d5ceec6e82caf9061ac
source_content_hash: 36782a9459e5438e275fe038f0e3c8fe1f5a6e30bcb4a22a9a05ad75cbf1c535
source_summary_hash: 05d04da40b5baf3d0778878664eb26ed16f2ef5df9db61409666434a16fbfcb6
generated_at: '2026-11-13T10:52:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Workspaces provide an abstraction layer for your overall organization
  and individual API keys.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 557cb7e8992e8bc1729937c4348b27427ac6e224f4f24503eb594b49114f6706
---

# Workspaces in the Anthropic API Console

The article describes Workspaces, then newly introduced in the Anthropic API Console, adding a management layer between an organization and individual API keys to separate development, staging, and production environments and different projects. Workspaces group keys, usage, and settings, assign user permissions, set monthly spend and rate limits, and allow per-workspace cost tracking; rate configurations for each workspace still fall under the organization's overall limits.

## Practical use

Provides a concrete design reference for budget allocation, permission management, and usage attribution in multi-project Claude deployments.

## Evidence and limitations

This is a historical feature description; it offers no permission matrix, limit-enforcement details, or deployment isolation strength, so a full security boundary cannot be inferred from it.

[Source](https://claude.com/resources/articles/workspaces)
