---
article_id: b23d25212a65143bbcdb
source_content_hash: f0bf0e5dcce273011c18ad8dfbf4ad69cb7c32e40efbd1ecf00015136c01af50
source_summary_hash: 1bdbe1c396850243494bfc18aea3eeef7983de6077a5354832fc6b1062ddeb09
generated_at: '2026-12-16T04:24:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Dora: Sampling and Benchmarking for 3D Shape Variational Auto-Encoders'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:02+00:00'
  input_hash: 16a247d7a7601b6963ddd2410446db22629aac54496e682ed8d4b0786af69a10
---

# Dora: Sampling and Benchmarking for 3D Shape Variational Auto-Encoders

Dora-VAE addresses detail loss in Vecset-based 3D shape VAEs caused by uniform point sampling by introducing Sharp Edge Sampling (SES), which detects edges with dihedral angles above a threshold (τ=30), samples their vertices and interpolated points, and merges them with uniform samples. A dual cross-attention (DCA) architecture encodes salient and uniform points separately before summing to produce latent codes; the model builds on 3DShape2VecSet and was trained on ~400k Objaverse meshes with 32 A100s for two days. The report also proposes Dora-bench, which stratifies GSO, ABO, Meta, and Objaverse test shapes into four detail tiers (~800 samples each) by salient-edge count and adds an SNE metric for normal-map reconstruction error in salient regions. With 1,280 latent codes, Dora-VAE beats XCube-VAE† and Craftsman-VAE on F-score, CD, and SNE across all tiers, approaching XCube-VAE with over 10,000 codes; ablations confirm both SES and DCA help. A 0.39B-parameter single-image-to-3D DiT diffusion model trained on Dora-VAE (32 A100s, three days) produces finer geometry than the same model trained on Craftsman-VAE†.

## Practical use

Shows how importance sampling improves detail reconstruction in Vecset-style 3D VAEs, offering a reference for compact-latent 3D generation pipelines; Dora-bench and the SNE metric can be reused to evaluate 3D VAEs across geometric complexity.

## Evidence and limitations

Conclusions rest on the authors' own Dora-bench and Objaverse training data, with evaluation limited to rigid object meshes—no textures or scenes. Quality degrades when compressing below 1,280 latent codes, and the image-to-3D comparison only covers the report's chosen baselines, as CLAY and Rodin Gen-1 could not be run.

[Source](https://arxiv.org/pdf/2412.17808)
