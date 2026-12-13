---
article_id: 56d6045081cdd455349b
source_content_hash: 175fa70195f1241042e660a81f6bee7c2ca85c77975dcecbbdb6586701e41f0b
source_summary_hash: 799133ec6f034ab96f921260df7ae11632ae7a7416555917dd5964ec7241f46c
generated_at: '2026-12-13T12:43:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 18,000 agents created by customers, and 90% of agent activity running
  on automated triggers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:39+00:00'
  input_hash: eb0c04a9630ec1313254f4aaf3dc0f7b48759e85e8f896b105e7d2d0899f1ca0
---

# How Notion ships and scales agents with Claude Managed Agents

A Q&A case study between Anthropic and Notion product manager Eric Liu. Notion launched External Agents on Claude Managed Agents, and within three weeks users created roughly 18,000 Claude agents executing about 140,000 steps, with 90% of conversation turns being automations triggered by pages, Slack messages, or scheduled tasks rather than direct chat. Notion reports that Managed Agents' infrastructure, sandboxing, and GitHub endpoints eliminated work it would otherwise have built itself, that a skills marketplace lets agents maintain their own skill libraries, and that prompt caching cut costs by about 90%.

## Practical use

Shows how an enterprise collaboration platform integrates third-party model capabilities through branded Claude agents, with concrete practices for agent permission management, trigger-based automation, and human approval workflows — useful reference for designing multi-agent collaboration and skill maintenance mechanisms.

## Evidence and limitations

Content comes from an official Anthropic customer case study Q&A; figures like the 18,000 agents and the 90% cost reduction are self-reported by Notion and not independently verified. It mainly reflects usage in the early post-launch period and does not guarantee results.

[Source](https://claude.com/customers/notion-qa)
