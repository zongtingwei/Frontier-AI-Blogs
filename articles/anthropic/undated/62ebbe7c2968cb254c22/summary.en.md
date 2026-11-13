---
article_id: 62ebbe7c2968cb254c22
source_content_hash: b35238be10c6f4583059724708a954e65851054ae4fec8f0d8184e77e6b0c20b
source_summary_hash: 0435d8d68e9926f49148a6b6e9f597027a9c5959f5fd9cd70cfd4fa766d66653
generated_at: '2026-11-13T10:51:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We propose a mitigation strategy which introduces a small set of designated
  shared features
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 70c969621cbffabeaa1de8a26df560ee8603196b44d2574fe23d8d3c91db299f
---

# Insights on Crosscoder Model Diffing

This research update finds that model-specific features extracted by Crosscoders tend to be higher-frequency and more polysemantic. Toy models suggest that with limited feature capacity, competition for shared features may force specific features to carry more information. The authors mitigate the competition by designating a small set of shared features with low sparsity penalties, extracting more interpretable specific features in comparisons of base versus fine-tuned models and ordinary assistants versus latent agents, though the reason the number of specific features is symmetric is not fully understood.

## Practical use

Offers a loss function adjustment reference for model diffing and reminds researchers to distinguish a specific feature's polysemanticity and activation frequency from genuine behavioral differences.

## Evidence and limitations

This is preliminary research with validation concentrated on specific model pairs and synthetic settings. Interpretable features corresponding to expected behavior does not prove capture of real mechanistic differences, let alone reliable safety detection capability.

[Source](https://transformer-circuits.pub/2025/crosscoder-diffing-update/index.html)
