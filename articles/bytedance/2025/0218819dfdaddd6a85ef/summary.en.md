---
article_id: 0218819dfdaddd6a85ef
source_content_hash: b60cb6445a7752ddc2ea0ffb2d0dd3dbd74ff262437a169ed55864a9b62cae11
source_summary_hash: 96550cb610ce11f3b2d05493c5d2226966a12b6d4d2e4f70456051ed0a710d24
generated_at: '2026-12-16T04:24:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Yuqing Wang1 Shuhuai Ren3 Zhijie Lin2† Yujin Han1
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:00+00:00'
  input_hash: 569fd8129bbac1ae376ff207491c5fae10fcffd8365b9923539fe8ba211936de
---

# PAR: Parallelized Autoregressive Visual Generation

PAR enables parallel generation in standard autoregressive visual models without architectural or tokenizer changes, exploiting that spatially close tokens have strong dependencies (hard to parallelize) while distant regions have weak ones. It first sequentially generates initial tokens per region to establish global structure, then predicts remaining tokens in parallel across regions, using within-group bidirectional and cross-group causal attention, 2D RoPE, and a few learnable transition tokens. On ImageNet 256x256 (343M to 3.1B models, VQGAN tokenizer, 300 epochs), PAR-4x cuts generation steps from 576 to 147 and inference time from 12.41s to 3.46s (FID 2.29 vs 2.18 for LlamaGen-3B), while PAR-16x reaches 9.5x speedup at 1.31s (FID 2.88, ~0.7 FID degradation); on UCF-101 video with MAGVIT-v2, PAR-16x achieves 12.6x speedup (3.44s vs 43.30s, FVD 103.4 vs 94.1). Ablations confirm the need for initial sequential generation (FID 3.67 to 2.61), full within-group attention (3.64 to 2.61), and distance-based ordering (raster-scan parallel FID 5.64 vs 2.61), with larger models mitigating parallel quality loss; supplementary material covers stacking with PyTorch compile (PAR-3B-16x at 0.43s) and conditional-entropy token dependency analysis.

## Practical use

Useful for researchers speeding up visual autoregressive inference: it offers a reordering and attention design directly applicable to standard AR transformers, complete FID/FVD and latency data across model scales on ImageNet and UCF-101, and ablations on parallelism degree, token ordering, and attention patterns, stackable with engineering optimizations like vLLM/compile.

## Evidence and limitations

Results cover class-conditional ImageNet 256x256 images and 128x128, 17-frame UCF-101 videos, with speed measured on a single A100 at batch size 1; FID/FVD are statistical proxies that may not fully reflect visual quality. Parallel video generation along the temporal dimension performed poorly and is left to future work, and the conditional-entropy analysis relies on Gaussian upper-bound approximations, serving only as a trend-level validation.

[Source](https://arxiv.org/pdf/2412.15119)
