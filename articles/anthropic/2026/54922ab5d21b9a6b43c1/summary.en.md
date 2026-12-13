---
article_id: 54922ab5d21b9a6b43c1
source_content_hash: 05204ce7ca7519df54f9307f4603a75dc027af826e63db6b4307344306ee61ab
source_summary_hash: d7f2c91e564bfd0cadfac9ce6a8fdcacd6430da6dc79eae34adc97a62b29dbf2
generated_at: '2026-12-13T12:40:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The weights of each model are set during training, and by the time
  you're sending requests they're read-only
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:53+00:00'
  input_hash: 58c27547745f28d46f5acc699bf2e0b03bd2ef7199feebf8aa4083f205fb0e1e
---

# Choosing a Claude model and effort level in Claude Code

The official article explains the difference between two Claude Code settings: model selection determines which frozen set of trained weights is used and the per-token cost, while effort level is an input sent with each request that controls how many files Claude reads, how much verification it does, and how deeply it advances multi-step tasks—not just thinking time. It offers guidance: use the model's default effort for most tasks, smaller models for routine tasks and larger models for hard or ambiguous tasks; on errors, first check the context, then decide whether the model lacks capability (switch to a larger model) or the effort was insufficient (raise effort). It notes Opus 4.8 at default effort produced better results with similar token counts, and Fable completes long multi-step work other models cannot match but has the highest per-token cost.

## Practical use

Helps Claude Code users understand tokenization, weights, and inference, and how to choose model and effort by task type and failure mode, trading off speed, cost, and quality.

## Evidence and limitations

Capability and cost comparisons and the Opus 4.8 and Fable performance claims come from the blog author's internal testing and official reports—empirical guidance, not guarantees; the post reflects product state at publication time. Effort does not hard-cap token consumption; the only hard limit is max_tokens.

[Source](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)
