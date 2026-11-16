---
article_id: 24f3a58610c18d6881a1
source_content_hash: 9c1f9de6e9d668a680b9e9f5d6deb73bf0fa43dfa6ad0083c3b59ae871e6fee6
source_summary_hash: 66bd0f6be6676e31661d6b1863296fe0107832c05bec7332137ac7a2a15e8d30
generated_at: '2026-11-16T11:07:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we examine what aspects of multimodal transformers – attention, losses,
  and pretraining data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  input_hash: 1c5741bdb7cba72cf1950358886ba3688175bc2280af540b6dce756135e64da2
---

# Data, Architecture, or Losses: What Contributes Most to Multimodal Transformer Success?

This blog describes a systematic analysis of multimodal transformer pretraining, examining the contributions of attention mechanisms, losses, and pretraining data. It finds that multimodal attention, where language and image transformers attend to each other, is crucial—even more important than greater depth or parameter count—and that the masked region modeling loss is not necessary. Dataset noise level and language similarity to the evaluation task predict performance better than dataset size.

## Practical use

Helps researchers decide whether to invest in architecture (multimodal attention) or data curation when designing multimodal models, and highlights that current image losses may not fully exploit the image modality.

## Evidence and limitations

Conclusions are based on the models of the time (e.g., UNITER, CLIP) and dataset analyses; they are correlational observations rather than causal proofs, and the noise-performance relationship requires validation on specific tasks.

[Source](https://deepmind.google/blog/data-architecture-or-losses-what-contributes-most-to-multimodal-transformer-success)
