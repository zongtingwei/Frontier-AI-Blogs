---
article_id: 615a501b4cc4237957ab
source_content_hash: 8610a15ac23f3b185c96dade9c3a3342dcfe4553469983ad6b0137b116f350a6
source_summary_hash: 10811aa6106a2810b86592fee8f1156e355178778f6d1b9aafea8da6988556ec
generated_at: '2026-11-13T10:51:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Crosscoders produce shared features across layers and even models.
  They have several applications:'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 12ab9313a6ba4acd7ad47914083140764ce805b1fc96841d6ed16009345e5f2e
---

# Sparse Crosscoders for Cross-Layer Features and Model Diffing

The research introduces sparse crosscoders that simultaneously read and reconstruct activations from multiple layers or models, using shared features to describe cross-layer structure and model differences. Experiments on an 18-layer model show better evaluation loss than per-layer sparse autoencoders at the same total feature count and a more concise overall activation representation, though reaching equal loss requires more training compute. A preliminary comparison of Claude 3 Sonnet and its base model isolated shared and model-specific features, but most specific features remain hard to interpret.

## Practical use

Provides methodological reference for studying cross-layer feature drift, fine-tuning-induced representational changes, and model scale differences, and helps distinguish dictionary feature efficiency, training compute efficiency, and overall representational sparsity.

## Evidence and limitations

The authors explicitly position it as preliminary research without systematic validation of feature interpretability. Simplified causal graphs may diverge from original model mechanisms, and cross-layer correlation structure alone cannot prove cross-layer superposition.

[Source](https://transformer-circuits.pub/2024/crosscoders/index.html)
