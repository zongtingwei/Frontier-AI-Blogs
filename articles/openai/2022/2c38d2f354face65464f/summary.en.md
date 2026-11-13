---
article_id: 2c38d2f354face65464f
source_content_hash: 7d1eb4d896f2f0e2dfb385328f5a9d473311df623aefc437faa54ccbd8bef0c6
source_summary_hash: b881a2fe36384d65ffab7a63711b8362ec277d40141468aa1d7c7f1d635a22dd
generated_at: '2026-11-13T10:53:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We show that explicitly generating image representations improves image
  diversity with minimal loss in photorealism and caption similarity.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:57+00:00'
  input_hash: 6ed998ed476e413ab2a74b6f64d4beb23353f2885f40b4a5216fef6d5bee1797
---

# Hierarchical text-conditional image generation with CLIP latents

The research proposes a two-stage image generation model: text is first mapped to a CLIP image embedding, then a diffusion decoder conditioned on that embedding generates the image. The authors report that explicitly generating image representations improves diversity with minimal loss in photorealism and caption similarity, and that the approach supports semantically and stylistically preserved image variations plus zero-shot text-guided editing; in prior-model comparisons, the diffusion prior was more compute-efficient and produced better sample quality than an autoregressive one.

## Practical use

A reference for understanding hierarchical designs linking text, image representations, and image generation, and for analyzing trade-offs between diversity and content preservation.

## Evidence and limitations

The abstract gives no concrete benchmark numbers, datasets, or failure cases; the prior-model comparison is limited to the experiments in the paper and cannot be generalized to all generation tasks.

[Source](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents)
