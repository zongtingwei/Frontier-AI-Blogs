---
article_id: b77363853b2dc774afb4
source_content_hash: 03b3e51c902b6c1cac04c0c973dc43f8131bbbdf594750dc09f627d05dad9d93
source_summary_hash: 9c9e1dc0b81bafe917c3087668ad68f9f74c20dff956fb5bc98cf2d90be0de90
generated_at: '2026-11-13T10:56:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We found that feature ablations have significantly greater impact on
  model performance than either of the controls.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:21+00:00'
  input_hash: b46e214bfe9ebbe13e9d74c9ad0eca4967f466ac09ef1d23c8c49f5ab5ec3a95
---

# Circuits Updates - April 2024

This update collects preliminary interpretability research from Anthropic's team. Using a four-layer model's residual stream as a case study, they observe that sparse autoencoder (SAE) loss falls roughly as a power law with compute budget, and they analyze how to allocate between feature count and training steps. The team describes adjustments to the sparsity penalty, initialization, and training schedule; with perturbation magnitude controlled, single-feature ablations affect model performance more than random-perturbation controls, supporting features' role in computation. The post also covers attribution sparsity objectives, path analysis, plans for interpretable architectures, and external research.

## Practical use

Useful as a reference for planning SAE compute budgets, comparing training configurations, and designing controlled feature-intervention experiments; it also suggests checking reconstruction quality, sparsity, and downstream behavioral effects together.

## Evidence and limitations

The authors explicitly frame the content as preliminary experiments and ideas. Scaling trends depend on the model, layer, and optimization settings, training changes were not individually ablated, lower SAE loss does not necessarily mean more useful explanations, and the feature-intervention results do not prove the model's computation has been fully recovered.

[Source](https://transformer-circuits.pub/2024/april-update/index.html)
