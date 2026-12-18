---
article_id: 745cade4a69feb19eaa9
source_content_hash: 05a2ba7f60d102b3954e6727947a2a1c6714c8e2c80de755d699128ff8b20ac0
source_summary_hash: ad87186be98f924c124ec7470bb6e08320ae250c280dcccc40cf08171e4c5535
generated_at: '2026-12-18T01:59:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a reversible generative model which uses invertible 1x1 convolutions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:33+00:00'
  input_hash: 48d749ac3bda1b2e5f46df2a6e80806940a881020cee3b4b348c354926731009
---

# Glow: Better reversible generative models

The blog introduces Glow, a reversible (flow-based) generative model extending NICE and RealNVP. Its key improvement is replacing fixed permutations with learnable invertible 1x1 convolutions, plus removing checkerboard masking layers and replacing batch normalization with activation normalization to simplify the architecture. On bits per dimension over CIFAR-10, ImageNet 32x32/64x64, and LSUN, Glow outperforms the previous best flow model RealNVP on all benchmarks except CIFAR-10; the model generates 256x256 samples in roughly 130ms on an NVIDIA 1080 Ti, and its latent space supports face interpolation and attribute manipulation, the latter requiring only a small amount of labeled data and no labels during training.

## Practical use

Useful for understanding flow-based generative models' advantages over GANs, VAEs, and autoregressive models (exact latent inference, exact log-likelihood, efficient parallel sampling and inference), as well as implementation details such as invertible 1x1 convolutions and their LU-decomposition form. Code and an online visualization tool were released at the time, making it suitable for implementing and reproducing flow models.

## Evidence and limitations

Results reflect blog-era evaluations; cited third-party papers were not verified, and sample quality was obtained at reduced temperature (0.7). The model has roughly 200 million parameters and about 600 convolutional layers with high training cost (the demo model trained on 5 machines with 8 GPUs each); the blog itself notes autoregressive models and VAEs still beat flow models on log-likelihood, and the face generation experiments used unlabeled training plus a small set of labeled attribute vectors.

[Source](https://openai.com/index/glow)
