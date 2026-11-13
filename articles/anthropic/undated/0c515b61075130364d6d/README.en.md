# Tracing Attention Computation Through Feature Interactions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article proposes QK attribution, decomposing pre-softmax attention scores into bilinear interactions between query-side and key-side features, supplemented by per-head contributions to graph edges, explaining why information is attended to and how it flows. The study analyzes mechanisms in Claude 3.5 Haiku across induction, antonyms, multiple-choice, and statement-judgment cases, validates some explanations with targeted interventions, and finds task-specific mechanisms operating alongside general heuristics.

## Practical use

Offers an analysis path for mechanistic interpretability: locate attention heads carrying feature influence, inspect QK feature interactions, and apply interventions—useful for studying entity binding, state tracking, and in-context learning.

## Evidence and limitations

Results come from initial case studies and cannot establish that heads run the same algorithm across all prompts. The method directly explains attention scores and cannot yet automatically surface key suppressed terms in cross-position competition; current graph construction also faces MLP attribution locality, reconstruction error, and long-context computational cost issues.

[Source](https://transformer-circuits.pub/2025/attention-qk/index.html)
