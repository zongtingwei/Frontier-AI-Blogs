---
article_id: a295234d0d8c3829de2d
source_content_hash: 93d7e71b1c962cdf06aa8771cc550003fb9412e2c1a56e5ae2a9f06d36a81c9f
source_summary_hash: 6b3f6c63093b225f26a3f069cf1921ededbba9539e3adf432ab16ada0f54d8f8
generated_at: '2026-11-13T10:51:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we allow the gradient to flow through straight-through estimator to
  all model parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 6adbb48ce5178d8c3d0a0af019b7a6fe7b144cf802ce6f362d5c94e1c36faa50
---

# Circuits Updates - January 2025

Anthropic shares configurations for training sparse autoencoders and crosscoders, using JumpReLU, a tanh sparsity penalty, and a pre-act loss targeting inactive features to reduce dead features. The writeup covers weight and bias initialization, data-scale normalization, Adam optimization, gradient clipping, gradual sparsity-penalty ramping, and end-of-training learning-rate decay. The authors also describe post-training normalization of decoder column norms to simplify feature analysis.

## Practical use

Offers a concrete starting point for training sparse feature models, particularly on handling dead features, initializing activation densities, unifying cross-dataset scales, and loss-weight scheduling.

## Evidence and limitations

The authors have not fully ablated all design choices, and the configuration is not proven optimal or universally effective. The page has corrected the initialization range, and the sparsity penalty coefficient is described inconsistently as roughly 10 and a default of 20, so readers should check context when reproducing.

[Source](https://transformer-circuits.pub/2025/january-update/index.html)
