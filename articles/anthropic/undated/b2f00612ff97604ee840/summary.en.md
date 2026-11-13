---
article_id: b2f00612ff97604ee840
source_content_hash: b29d23009db61b32e16811cd1b1612f48893ff3b3c784a6bef0526f41ff9e41a
source_summary_hash: 281c230eead7db09032ef82b67a92467eddcaa237a348d7b620d2040e477904f
generated_at: '2026-11-13T10:51:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It also modestly improves an LLM's ability to predict which feature
  in a candidate set
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 54b58466ff95f99c2ce74fc5c04dd668c4725b0bcbfdc5bc022ad037650ef4ff
---

# Circuits Updates – May 2026

This article explores why features with similar activation examples and direct output tendencies can have different effects on model behavior, and proposes viewing downstream connections via TWERA ranking combined with co-activation statistics. Across 10 groups of 3–5 candidate features each, Opus 4.7 predicted which feature intervention would change a response; with full descriptions provided, the mean normalized rank of the correct feature dropped from 0.457 (activation examples only) to 0.355. Intervention case studies on color responses and a simulated blackmail scenario further demonstrate the discriminating value of downstream connections.

## Practical use

Offers a reference for feature interpretation, intervention candidate selection, and model auditing: beyond observing when a feature activates, also examine which downstream computations it connects to form more targeted behavioral hypotheses.

## Evidence and limitations

This is preliminary research with few candidate groups selected under specific conditions; improved ranking does not imply high prediction accuracy or a complete causal explanation. The blackmail result comes from manual feature intervention in a specific simulated scenario and cannot be generalized to model behavior in natural use.

[Source](https://transformer-circuits.pub/2026/may-update/index.html)
