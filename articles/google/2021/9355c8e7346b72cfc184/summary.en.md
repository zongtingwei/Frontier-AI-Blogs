---
article_id: 9355c8e7346b72cfc184
source_content_hash: 4ab85fa357f08966f00b83812de338d563b72c940e45f68e9a52beab478fa631
source_summary_hash: 140284b3619e375316afcffe3249e1452cfe4aab6cdb70ff034dae0fa9b00768
generated_at: '2026-11-16T11:06:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Perceiver IO uses a global attention mechanism that generalizes across
  many different kinds of data.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:27+00:00'
  input_hash: 780b3f581ca9e8b760d358194a739d8713077e129e6d89c6e499cec5e1d811f6
---

# Perceiver and Perceiver IO: General-purpose Architectures for Many Data Types

This blog introduces DeepMind's Perceiver, presented at ICML 2021, and its successor Perceiver IO. Built on Transformer attention, the architecture first encodes inputs into a small latent array, decoupling computation from input size, so it can handle images, point clouds, audio, video and their combinations; Perceiver IO further decodes from the latent array via attention, producing varied outputs for language, vision, multimodal tasks and StarCraft II, and achieves state-of-the-art results on optical flow estimation at the time.

## Practical use

Explains how a general attention architecture sidesteps standard Transformers' input-size limits; the code is open sourced on GitHub for researchers to reuse on multi-type input/output tasks.

## Evidence and limitations

Performance claims come from the papers and benchmarks available at publication time; Figure 3's optical flow results are official illustrations, and exact benchmark numbers require the original papers.

[Source](https://deepmind.google/blog/building-architectures-that-can-handle-the-worlds-data)
