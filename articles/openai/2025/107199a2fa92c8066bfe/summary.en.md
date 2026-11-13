---
article_id: 107199a2fa92c8066bfe
source_content_hash: 7659326bc6f690b9bbd0923f64b0bf7074f30e7a6b03f21f9b1b072a3f4aedfb
source_summary_hash: 7edc253e69c32359e9323ea311bc89e95b04c46877110bd38165c737d9a7a61b
generated_at: '2026-11-13T10:49:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fin’s system is modular by design, supporting multiple modalities like
  chat, email, and voice
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:46+00:00'
  input_hash: df5aa19a5741730813d1599f6fb8078f433dfbfaaa9d566460b5b4c04775f3f2
---

# Intercom's three lessons for creating a sustainable AI advantage

Using its customer-service agent Fin as an example, Intercom distills its experience into experimenting with models early, building rigorous evaluation pipelines, and adopting a modular architecture that can be adjusted as models upgrade. The team combines offline tests on real support conversations with online A/B trials, checking instruction following, tool calling, resolution rate, and satisfaction; the company reports GPT-4.1 balanced reliability and low latency in its task evaluations, cutting cost by 20% versus GPT-4o. Choosing models per task also simplified some workflows originally planned around reasoning models.

## Practical use

Useful as a reference for a model-selection process spanning offline evaluation to online validation, and for decoupling model swaps from business architecture.

## Evidence and limitations

Cost and reliability results come from Intercom's own scenarios, without full data or independent verification. The article labels a completion metric as Pass@k while requiring all five runs to succeed, so readers should interpret it under that specific definition.

[Source](https://openai.com/index/intercom)
