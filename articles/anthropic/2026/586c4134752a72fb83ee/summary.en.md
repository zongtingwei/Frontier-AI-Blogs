---
article_id: 586c4134752a72fb83ee
source_content_hash: 20844158075f62ae9f8b26bac6485af78355806af127d7a990720ff1f0998d40
source_summary_hash: 3c196268dc48a54998ac6deda76f41857d35f07bbf9795b823862c790e55e208
generated_at: '2026-12-06T00:41:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now manage Claude Platform resources as code with the Anthropic
  Terraform provider, in beta.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-06T00:47:58+00:00'
  input_hash: 85ee5f5074f6e0fd24467820710032cd2ba86ce51836b2fb5ddf54f2c3c90276
---

# Manage Claude Platform Resources with Terraform

The post introduces the official Anthropic Terraform provider, then in beta, for managing Claude Platform resources as code through existing infrastructure review, plan, and apply workflows. It covers workspaces, service accounts, Workload Identity Federation issuers and rules, and Claude Managed Agents agents, environments, vaults, and skills. The provider is available from the Terraform Registry, with source code on GitHub.

## Practical use

Teams can bring these platform resources into existing Terraform infrastructure workflows to review and apply resource changes consistently.

## Evidence and limitations

The post describes the management scope and installation entry points but provides no deployment examples or validation of results. It explicitly notes that resource types and parameters may change during beta.

[Source](https://claude.com/changelog/manage-claude-platform-with-terraform)
