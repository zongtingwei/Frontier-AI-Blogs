---
article_id: 333e0c55f79fe289346b
source_content_hash: 378491bacdb33e68810339bb7fc2ec8be1f49789e1c67fd8435de4cf71826a19
source_summary_hash: 8cf4791a00e601ada145a150d40fda7c0f224785b8373baec4cb9e2d1d9ee44b
generated_at: '2026-11-16T15:50:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: DiG-S/2 is 2.5× faster and saves 75.7% GPU
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: a4092b9d57fe9ab3e17d016c77e5574e19fa2d26f8be6ddb9cc8cbaff7e027d9
---

# DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention

This technical report introduces DiG (Diffusion Gated Linear Attention Transformers), which replaces the quadratic-complexity self-attention in DiT with gated linear attention (GLA) of sub-quadratic complexity in a 2D diffusion backbone. To address the lack of local perception from unidirectional scanning in linear models, it adds a lightweight Spatial Re-direction and Enhancement Module (SREM) that controls four scan directions via block-wise alternating transposes/flips plus an identity-initialized 3×3 depthwise convolution, and offers plain and U-shape architectures at four scales (S/B/L/XL, 4.10–89.40 Gflops). Training follows the DiT recipe (AdamW, lr 1e-4, EMA 0.9999, DDPM simple loss with full-loss covariance training); on ImageNet 256×256 class-conditional generation, DiG-XL/2 (400K iterations) reaches FID 18.53 versus 19.47 for DiT-XL/2 under the same hyperparameters, and with classifier-free guidance DiG-XL/2 (1.2M) reaches FID 2.07 versus 2.27 for DiT-XL/2-G (7M). On efficiency, at 1792 resolution DiG-S/2 trains 2.5× faster than DiT-S/2 and saves 75.7% GPU memory; at 1024 resolution DiG-XL/2 is 4.2× faster than Mamba-like models, and at 2048 resolution 1.8× faster than DiT with FlashAttention-2; at 512 resolution U-DiG-S/1 improves FID by more than 16.2 over DiG-S/2.

## Practical use

Provides a concrete design for a linear-complexity backbone for long-sequence (e.g., high-resolution image) diffusion models: the SREM ablations on block-wise scanning and identity-initialized DWConv directly inform engineering of linear attention for visual diffusion. The per-resolution speed/memory comparisons (Figures 2 and 3) and ImageNet FID baselines help decide whether to adopt it in place of DiT.

## Evidence and limitations

Efficiency gains mainly appear at 512 resolution and above; at 256 resolution it is comparable to, not faster than, DiT. The report notes that building Sora-like large foundation models on DiG remains unexplored, results are limited to ImageNet class-conditional image generation (no video or audio validation), and training iterations (400K/1.2M) are below DiT-XL/2-G's 7M, so training budgets differ across comparisons.

[Source](https://arxiv.org/pdf/2405.18428)
