---
article_id: e9c6b6d4486520e1df40
source_content_hash: 5fa7625a2daeeec3136ebf888dbeb239c3206606ae4a753701e5c07fb689b000
source_summary_hash: 17407d36b49ba0ecbc0c247ce31aedf30040e29ceaf1f6a3237a3ff44b3295d6
generated_at: '2026-12-15T03:54:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude then reads the first message of each new chat to choose the
  model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:32+00:00'
  input_hash: c85d5cc76708c5ef342c2cd7528444e3022d537e8e160b97dc7c4fb860fef2a7
---

# Introducing a model router for Claude Enterprise

The blog introduces Auto, a beta model router for Claude Enterprise. Once admins enable it, Claude reads the first message of each new conversation, selects among Haiku 5.5, Sonnet 5.5, and Opus 5.5, and sets an effort level; the chosen model is generally kept for the conversation to reuse prompt caching. In Anthropic's testing, Auto was roughly cost-neutral overall, though organizations that previously defaulted to smaller models saw slight cost increases. Auto is opt-in, overrides usage limits for the three models once enabled, and is not available to some organizations, such as those with zero data retention or HIPAA configurations.

## Practical use

Helps enterprise admins understand Auto's model-matching rules, cost impact, how effectiveness is measured in Analytics, and access restrictions when deciding whether to enable it.

## Evidence and limitations

Cost figures come from Anthropic's internal testing and vary by organization. The feature is in beta, and model-matching rules may change as new models are released.

[Source](https://claude.com/resources/articles/auto-model-router)
