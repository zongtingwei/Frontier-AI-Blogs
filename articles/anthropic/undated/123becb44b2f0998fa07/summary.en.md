---
article_id: 123becb44b2f0998fa07
source_content_hash: 41d8d3736da79ecb9a05c9fb37ad3723313909304ad4bd08a581ac2de9ea6859
source_summary_hash: 98a94e2ae7c500ed3aede01ef76b9d94dc15b7a5cab45682d824569d82f4c00a
generated_at: '2026-11-13T10:52:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we see features that fire for the same concept across many different
  languages.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:18+00:00'
  input_hash: 3c425aa573f29df559a736348b7ad5850839da12239cc2bd28ff5c0c0ae3d950
---

# Circuits Updates - January 2024

This research update summarizes attention superposition toy models, MNIST dictionary learning, and preliminary results scaling interpretable feature extraction to eight-layer and billion-parameter models, including conceptual features activating across languages. It also introduces Ghost Grads for recovering dead neurons and attempts to approximate inter-layer computation with sparse models. Through counterexamples based on cross-layer superposition and activation-magnitude encoding, the authors note that forcing sparsity does not guarantee monosemanticity, and list open questions and related work.

## Practical use

Provides topic and experiment-design reference for mechanistic interpretability research, especially for distinguishing evidence gaps between interpretable features, real internal mechanisms, and full feature coverage.

## Evidence and limitations

The content is explicitly preliminary experiments and research notes; feature displays carry selection bias and full recovery of true features is not established. The source also notes the team later changed its view on Ghost Grads, so conclusions here should not be treated as final recommendations.

[Source](https://transformer-circuits.pub/2024/jan-update/index.html)
