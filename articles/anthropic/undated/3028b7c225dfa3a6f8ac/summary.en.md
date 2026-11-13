---
article_id: 3028b7c225dfa3a6f8ac
source_content_hash: 59648e0df29e69bb73da3c4f3a8e2148b76d1dd2b54fd46c1d901751bd835448
source_summary_hash: 66391b31a4963221c49aa9053f19a35586a929f58210c4a2c1fa02f0e4ac2481
generated_at: '2026-11-13T10:52:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We wonder if it might be possible to answer both of these questions
  at once
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:18+00:00'
  input_hash: 956f1c9fe5c431e998abfdccd955c8ca2485b23143e3d534e2fe27c772ed3574
---

# Circuits Updates — May 2023

This update focuses on superposition: using dictionary learning to extract features from model activations and exploring feature counts via sparse coding and total dictionary information; in synthetic experiments, solutions matching the true number of factors lie on the rate–distortion tradeoff frontier. It also discusses biases in dictionary learning and pseudo-feature risks, shows cross-attention-head circuit superposition and feature manifold discretization in toy models, and compiles related mechanistic interpretability research.

## Practical use

Helps readers understand definitional, dictionary-size, and decoding-assumption issues in sparse feature extraction, and reminds researchers to avoid interpreting individual attention heads in isolation.

## Evidence and limitations

These are informal research notes, with core experiments mostly on synthetic data or toy models; the authors have not confirmed that sparse decomposition reveals the fundamental features of real models, and some geometric and discretization phenomena may stem from optimization problems.

[Source](https://transformer-circuits.pub/2023/may-update/index.html)
