# DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/26effa272930fdb328de80e80d1a6768c0eddbf2cd87240f3a815a5b522daff3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-11-26

This technical report introduces DiG (Diffusion Gated Linear Attention Transformers), which replaces the quadratic-complexity self-attention in DiT with gated linear attention (GLA) of sub-quadratic complexity in a 2D diffusion backbone. To address the lack of local perception from unidirectional scanning in linear models, it adds a lightweight Spatial Re-direction and Enhancement Module (SREM) that controls four scan directions via block-wise alternating transposes/flips plus an identity-initialized 3×3 depthwise convolution, and offers plain and U-shape architectures at four scales (S/B/L/XL, 4.10–89.40 Gflops). Training follows the DiT recipe (AdamW, lr 1e-4, EMA 0.9999, DDPM simple loss with full-loss covariance training); on ImageNet 256×256 class-conditional generation, DiG-XL/2 (400K iterations) reaches FID 18.53 versus 19.47 for DiT-XL/2 under the same hyperparameters, and with classifier-free guidance DiG-XL/2 (1.2M) reaches FID 2.07 versus 2.27 for DiT-XL/2-G (7M). On efficiency, at 1792 resolution DiG-S/2 trains 2.5× faster than DiT-S/2 and saves 75.7% GPU memory; at 1024 resolution DiG-XL/2 is 4.2× faster than Mamba-like models, and at 2048 resolution 1.8× faster than DiT with FlashAttention-2; at 512 resolution U-DiG-S/1 improves FID by more than 16.2 over DiG-S/2.

## Practical use

Provides a concrete design for a linear-complexity backbone for long-sequence (e.g., high-resolution image) diffusion models: the SREM ablations on block-wise scanning and identity-initialized DWConv directly inform engineering of linear attention for visual diffusion. The per-resolution speed/memory comparisons (Figures 2 and 3) and ImageNet FID baselines help decide whether to adopt it in place of DiT.

## Evidence and limitations

Efficiency gains mainly appear at 512 resolution and above; at 256 resolution it is comparable to, not faster than, DiT. The report notes that building Sora-like large foundation models on DiG remains unexplored, results are limited to ImageNet class-conditional image generation (no video or audio validation), and training iterations (400K/1.2M) are below DiT-XL/2-G's 7M, so training budgets differ across comparisons.

[Source](https://arxiv.org/pdf/2405.18428)
