---
article_id: 0c515b61075130364d6d
source_content_hash: 80008872dc14e33ee39f2ab85f7d42fbf2f7b877b9d8dc79ee0faf9c21cdc74f
source_summary_hash: 9fd5225b1673af4a569ea445463b378181b14a4153b245e3c2e7173877a5ebf2
generated_at: '2026-11-13T10:52:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our method is centered on “QK attributions,” which describe attention
  head scores as a bilinear function
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 376dad4878c204c68cb517402f73dd4b360c2c0ce1c8f737df4b698bc6751b81
---

# Tracing Attention Computation Through Feature Interactions

The article proposes QK attribution, decomposing pre-softmax attention scores into bilinear interactions between query-side and key-side features, supplemented by per-head contributions to graph edges, explaining why information is attended to and how it flows. The study analyzes mechanisms in Claude 3.5 Haiku across induction, antonyms, multiple-choice, and statement-judgment cases, validates some explanations with targeted interventions, and finds task-specific mechanisms operating alongside general heuristics.

## Practical use

Offers an analysis path for mechanistic interpretability: locate attention heads carrying feature influence, inspect QK feature interactions, and apply interventions—useful for studying entity binding, state tracking, and in-context learning.

## Evidence and limitations

Results come from initial case studies and cannot establish that heads run the same algorithm across all prompts. The method directly explains attention scores and cannot yet automatically surface key suppressed terms in cross-position competition; current graph construction also faces MLP attribution locality, reconstruction error, and long-context computational cost issues.

[Source](https://transformer-circuits.pub/2025/attention-qk/index.html)
