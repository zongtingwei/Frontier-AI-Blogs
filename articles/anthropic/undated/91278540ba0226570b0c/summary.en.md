---
article_id: 91278540ba0226570b0c
source_content_hash: 394eb05045f6f6be1f17199d4ea710ea3ffb896b38cacc72d0f6be1cfa4b9f23
source_summary_hash: d14a00a90c6379944fef406276cc8ba12bee68835de0d69c2182ea5ffb497b49
generated_at: '2026-11-13T10:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: DPI is a method for initializing our weight matrices with a noisy version
  of true data points.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:24+00:00'
  input_hash: e9c6ac6de46e511538c09a2ebfcae4d0840ec71fa06bc9389301527eebbebd34
---

# Circuits Updates - October 2025

Two preliminary studies are reported. In sparse autoencoders from Haiku 3.5 through Sonnet 4.5, researchers found concept features activating across natural language, ASCII, and SVG, and some feature interventions changed the expression or parts of text drawings. A second set of experiments proposes Data Point Initialization (DPI), initializing dictionaries with a mix of true activations and random vectors; in the largest SAE experiment, L0 dropped roughly 17% and reconstruction MSE improved about 4%, with smaller gains for a weak causal crosscoder.

## Practical use

Provides experimental ideas for studying text-visual representations, feature interventions, and sparse dictionary training; DPI only changes initialization and is a training setting worth comparing in replication experiments.

## Evidence and limitations

The authors explicitly frame the results as preliminary lab-communication findings. The vision experiments mainly involve concrete entities; feature activation mechanisms and abstract semantics remain unclear, and improved L0 and reconstruction error do not establish that features are correctly interpreted.

[Source](https://transformer-circuits.pub/2025/october-update/index.html)
