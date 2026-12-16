---
article_id: 2ac043729bf734ad6a4d
source_content_hash: 0f617f5d42a95fdc202bc143d41c234ed83fb6909a92c15526201f743bc42ba3
source_summary_hash: d4b67f46108d3288ab4df3a9df0a86bba672b5a7f88465511fdbc85bbf13a161
generated_at: '2026-12-16T04:24:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SeedVR is over 2× faster than existing diffusion-based video restoration
  approaches
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:01+00:00'
  input_hash: 8091d267bb9c69ffe6e9af3acc16dab48cb5d9ccbe31e7cf97bd4472d998babb
---

# SeedVR: A Diffusion Transformer for Generic Video Restoration

SeedVR is a diffusion transformer for general-purpose video restoration with about 2.48B parameters (2.2B main model plus a video autoencoder), initialized from SD3-Medium. Key designs include Swin-MMDiT modules that replace full attention with 64×64 shifted-window attention (with 3D RoPE and variable-size windows for arbitrary resolutions) and a from-scratch causal video VAE (CVVAE) with 4× temporal and 8× spatial compression and 16 latent channels, achieving rFVD of 1.85, 69.5% lower than the next best, CogVideoX. Trained for roughly 30,000 GPU-hours on 256 H-100 GPUs with ~10M images and 5M videos using progressive resolution/duration training and precomputed latents/text embeddings, it leads on 4 of 6 benchmarks across synthetic, real-world, and AI-generated video sets, excels on perceptual metrics (DISTS, LPIPS, DOVER), and is at least 2× faster than existing diffusion-based restoration methods.

## Practical use

Useful for video restoration and generation researchers: it shows how shifted-window attention can replace full attention in diffusion transformers to remove patch-sampling and resolution constraints; the ablations on window size (5×64×64 chosen) and training efficiency strategies (precomputed latents, progressive training) inform large-scale video model training; CVVAE design and VAE comparison data help evaluate video latent compression.

## Evidence and limitations

The model demands large compute (~30k H-100 GPU-hours) and uses internal training data, so reproducibility details are incomplete. It underperforms some non-diffusion methods on pixel-level metrics (e.g., PSNR 20.44 vs RealViFormer's 23.34 on REDS30, with the authors citing a perceptual-quality focus); synthetic degradation matches training degradation, real-world generalization rests on no-reference metrics, and speed/performance comparisons are author-reported results from the report's test setups.

[Source](https://arxiv.org/pdf/2501.01320)
