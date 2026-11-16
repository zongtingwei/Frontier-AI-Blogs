---
article_id: df4cd742da089df8b339
source_content_hash: 01fa10dc33acc3560778580b60a271f1ca1511b1b7ee2a07e1e18f32cdd9c278
source_summary_hash: 5d30256b15f4307c891a10818fb922d3013050a057e844db88de10d2e905bd0a
generated_at: '2026-11-16T11:06:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the same network performed much worse in the 'extrapolation' regime
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:20+00:00'
  input_hash: e9da12c9359345c6569370a4e497e6aa151f40228f71fc4e2c3b63372cbefe83
---

# Measuring abstract reasoning in neural networks

This blog describes a DeepMind study that builds a matrix-problem generator inspired by human IQ tests, constraining abstract factors (e.g., applying the 'progression' relation to color versus size) differently in training and test sets to systematically probe generalization. The best-performing Wild Relation Network (WReN) achieved over 75% absolute performance under the same-distribution regime and generalized notably well on interpolation and unfamiliar combinations of known relations, but performed much worse on extrapolation and entirely new attributes; models also trained to predict the 'reason' for answers generalized better.

## Practical use

Provides an experimental paradigm and a publicly released dataset for evaluating abstract reasoning and generalization in neural networks, useful for designing held-out generalization tests and comparing architectures across regimes.

## Evidence and limitations

Conclusions come from specific synthetic matrix tasks; networks performed poorly in almost all extrapolation and unfamiliar-attribute cases, and the blog explicitly cautions against drawing universal conclusions about generalization.

[Source](https://deepmind.google/blog/measuring-abstract-reasoning-in-neural-networks)
