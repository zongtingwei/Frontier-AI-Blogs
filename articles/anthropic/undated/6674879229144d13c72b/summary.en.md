---
article_id: 6674879229144d13c72b
source_content_hash: 3186f8adec6011a89ba3210ebb7bd820b8b7f6628bd6eec3d43aebfccdb16d38
source_summary_hash: ec32e092df80663e8e136952e3a95bf4458e0c2b451c3384952a5f354f72b911
generated_at: '2026-11-13T10:51:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Unfortunately, we found that the features in these autoencoders were
  much harder to interpret.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:18+00:00'
  input_hash: 15f1a42c2c73fe21b7001da5dca799d4f9f65f2c5a9202d027f870ae72b03415
---

# Circuits Updates - February 2024

This research note discusses ultra-low-density features in sparse autoencoders, proposing that their converging encoding directions relate to weakly activating neurons, pre-encoding bias, and the L1 penalty, and records experiments on optimizer, normalization, and learning-rate adjustments. The authors also report that an implementation bug in ghost grads unexpectedly improved training loss, and that while a tanh penalty improved the sparsity/loss-recovery tradeoff, it produced more high-frequency, hard-to-interpret features, so that direction was shelved.

## Practical use

Offers failure analysis and ablation leads for sparse autoencoder training, reminding researchers to check reconstruction metrics, feature survival, and interpretability together rather than optimizing loss alone.

## Evidence and limitations

The authors explicitly frame this as preliminary experimentation; the note states views on Beta1, pruning, and ghost grads changed in later updates. Single-layer model gains cannot be directly extrapolated to large models.

[Source](https://transformer-circuits.pub/2024/feb-update/index.html)
