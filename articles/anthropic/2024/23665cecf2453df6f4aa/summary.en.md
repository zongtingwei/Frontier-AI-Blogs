---
article_id: 23665cecf2453df6f4aa
source_content_hash: 3fb525856691cbbf0f36c80f1e8d6ed65dfc31f96428c9316eb0a2be57a64d23
source_summary_hash: adefac5293bc17c48249d0523deaa30e8a80aaab71188028632647647d0b2e76
generated_at: '2026-11-13T10:55:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We define the persuasiveness metric as the difference between the final
  and initial support scores
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:16+00:00'
  input_hash: e01aa496dd7fb3d19d20a91fe23f3000c4152747fe3d08d00f528d9211da4d3d
---

# Measuring the persuasiveness of language models

The study covered 28 less polarized topics and 56 claims, asking participants to read arguments written by humans or models and measuring persuasiveness as the change in support scores before and after reading. Per the official report, later generations were more persuasive than earlier ones within both compact and frontier model tiers, and Claude 3 Opus did not differ from human authors with statistical significance. Prompt strategies allowing fabricated evidence were generally the most persuasive, suggesting prompt-based persuasion ability may relate to misinformation risk.

## Practical use

Provides a reusable pre/post test design and public data, suited to research on model persuasion ability, prompt strategy differences, and related misuse risks.

## Evidence and limitations

The experiment involved only English, largely US-context single-turn arguments and immediate self-reported attitudes; human authors were not persuasion experts. Long-term behavior was not measured, and statistical non-significance does not prove equal capability.

[Source](https://www.anthropic.com/research/measuring-model-persuasiveness)
