---
article_id: 0946f0572a4879141749
source_content_hash: e50f8765b3bc504e3ac1232b77d29948bab2d6ed272cb5d6069d1d5fe6351548
source_summary_hash: bc061a0089708a109dd42e323eccbaa3bd55bd3ef5fb60f92203073b6a80dbea
generated_at: '2026-11-13T10:52:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Using a sparse autoencoder, we extract a large number of interpretable
  features from a one-layer transformer.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:18+00:00'
  input_hash: 72908b08132d1b2ec409e8a9ef8d891ef1e77f696c600c49a80c9b8090bcb0f1
---

# Towards Monosemanticity: Decomposing Language Models With Dictionary Learning

The study uses sparse autoencoders to decompose the MLP activations of a 512-neuron layer in a one-layer Transformer into more interpretable features, focusing on 4,096 features from one training run. Human and automatic evaluations found features more interpretable than individual neurons, and ablation and fixed-activation experiments show some features causally affect predictions and generation of content such as Arabic script and base64. The paper also documents feature splitting as dictionary size grows, similar features across differently seeded models, and finite-state-machine-like behavior linked through generated tokens.

## Practical use

Provides mechanistic interpretability researchers an experimental template spanning activation decomposition, feature interpretation, and causal intervention; training details and visualizations help reproduce sparse autoencoder configurations, dead-feature resampling, and feature validation methods.

## Evidence and limitations

Core experiments are limited to small one-layer models, and quantitative cross-model comparisons mainly use same-architecture, same-data models differing only in seed. Weakly activating features may remain polysemantic, case studies are cherry-picked, evaluation excludes dead and very low-density features, and recovered loss contribution is not a full explanation; scaling to frontier models remains unverified and costly.

[Source](https://transformer-circuits.pub/2023/monosemantic-features/index.html)
