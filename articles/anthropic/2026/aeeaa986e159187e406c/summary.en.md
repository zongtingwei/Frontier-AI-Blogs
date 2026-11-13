---
article_id: aeeaa986e159187e406c
source_content_hash: 431526b3d568f986f13f5e3bfff6639c797027a55c2cfc9e5cc623755c479a0f
source_summary_hash: 959d6e2817bd1ec4deab398cb0b075975b8d73cfd7d73b7926d29adef7affc11
generated_at: '2026-11-13T10:46:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Nothing about an agent changes except through a pull request someone
  approves
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 9de444b7b8768cc2d1d061194d0d771720cdc807f9c1f7560f4df1fa48add361
---

# How ABC Legal turned every employee into a builder with Claude Managed Agents

The article describes how ABC Legal migrated employee-built automations to Claude Managed Agents, using Git, PR approvals, and unified configuration management for deployment, versioning, and auditing. The company reports that as of July 2026 it has over 50 production agents spanning legal document processing, finance, and operations, with labor cost reductions of up to about 50% for some tasks. For tasks with human scoring feedback, the company separates execution, feedback collection, and tuning, with a tuning agent proposing prompt or configuration changes that are applied after human approval.

## Practical use

Provides a concrete governance example for business staff building agents, including templated deployment, clear ownership, human approval, feedback loops, and per-task cost accounting.

## Evidence and limitations

Efficiency, cost, and accuracy figures are company-reported, lacking independent verification and full measurement methodology; the feedback tuning modifies prompts and configurations, not model weights, and some tasks still require human approval.

[Source](https://claude.com/resources/articles/how-abc-legal-turned-every-employee-into-a-builder-with-claude-managed-agents)
