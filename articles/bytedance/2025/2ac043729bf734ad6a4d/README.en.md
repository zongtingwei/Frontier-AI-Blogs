# SeedVR: A Diffusion Transformer for Generic Video Restoration

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/2c7af7b4f86e5ce561f0c0fa5452b7ac6fae082d3285c616222b79bc03730caf.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-22

SeedVR is a diffusion transformer for general-purpose video restoration with about 2.48B parameters (2.2B main model plus a video autoencoder), initialized from SD3-Medium. Key designs include Swin-MMDiT modules that replace full attention with 64×64 shifted-window attention (with 3D RoPE and variable-size windows for arbitrary resolutions) and a from-scratch causal video VAE (CVVAE) with 4× temporal and 8× spatial compression and 16 latent channels, achieving rFVD of 1.85, 69.5% lower than the next best, CogVideoX. Trained for roughly 30,000 GPU-hours on 256 H-100 GPUs with ~10M images and 5M videos using progressive resolution/duration training and precomputed latents/text embeddings, it leads on 4 of 6 benchmarks across synthetic, real-world, and AI-generated video sets, excels on perceptual metrics (DISTS, LPIPS, DOVER), and is at least 2× faster than existing diffusion-based restoration methods.

## Practical use

Useful for video restoration and generation researchers: it shows how shifted-window attention can replace full attention in diffusion transformers to remove patch-sampling and resolution constraints; the ablations on window size (5×64×64 chosen) and training efficiency strategies (precomputed latents, progressive training) inform large-scale video model training; CVVAE design and VAE comparison data help evaluate video latent compression.

## Evidence and limitations

The model demands large compute (~30k H-100 GPU-hours) and uses internal training data, so reproducibility details are incomplete. It underperforms some non-diffusion methods on pixel-level metrics (e.g., PSNR 20.44 vs RealViFormer's 23.34 on REDS30, with the authors citing a perceptual-quality focus); synthetic degradation matches training degradation, real-world generalization rests on no-reference metrics, and speed/performance comparisons are author-reported results from the report's test setups.

[Source](https://arxiv.org/pdf/2501.01320)
