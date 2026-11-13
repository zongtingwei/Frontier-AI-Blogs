---
article_id: ed45b16af9c96651aaec
source_content_hash: dd6da24bc1aa6eff304f78b6e71e404374a2473dfc6fa909bb620eaab369a760
source_summary_hash: e002bb549495b93d045a0fce4d971550dafdbd65213cb724dc5b8780c08914e5
generated_at: '2026-11-13T10:48:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The constitution is a crucial part of our model training process
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:12+00:00'
  input_hash: 464489edf398ef31543491b3e2f2eeda7342909258ae11f11a2c23c88769a558
---

# Claude's new constitution

Anthropic released a new constitution for Claude, expanding a standalone list of principles into a training document that explains values, behavioral rationale, and conflict tradeoffs, published under a CC0 license. Its overall priority order is broad safety, ethics, following company guidance, and helping users, while retaining hard constraints on high-risk behaviors. The constitution is also used to generate synthetic training data, and the article discusses human oversight, honesty, and uncertainty about model consciousness and moral status.

## Practical use

Helps readers understand Claude's intended behavior and how value conflicts are handled, and serves as a reference for designing training specs, synthetic data, and behavioral evaluations.

## Evidence and limitations

The constitution expresses training objectives and cannot prove outputs always conform to these principles; it mainly applies to general Claude models, with some specialized models not fully aligned to it.

[Source](https://www.anthropic.com/news/claude-new-constitution)
