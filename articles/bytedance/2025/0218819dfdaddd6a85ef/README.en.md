# PAR: Parallelized Autoregressive Visual Generation

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/8f24615ecd3070095274daf17b20c411745feaf4cd3ec3aeb294b5544bc600a7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-04-03

PAR enables parallel generation in standard autoregressive visual models without architectural or tokenizer changes, exploiting that spatially close tokens have strong dependencies (hard to parallelize) while distant regions have weak ones. It first sequentially generates initial tokens per region to establish global structure, then predicts remaining tokens in parallel across regions, using within-group bidirectional and cross-group causal attention, 2D RoPE, and a few learnable transition tokens. On ImageNet 256x256 (343M to 3.1B models, VQGAN tokenizer, 300 epochs), PAR-4x cuts generation steps from 576 to 147 and inference time from 12.41s to 3.46s (FID 2.29 vs 2.18 for LlamaGen-3B), while PAR-16x reaches 9.5x speedup at 1.31s (FID 2.88, ~0.7 FID degradation); on UCF-101 video with MAGVIT-v2, PAR-16x achieves 12.6x speedup (3.44s vs 43.30s, FVD 103.4 vs 94.1). Ablations confirm the need for initial sequential generation (FID 3.67 to 2.61), full within-group attention (3.64 to 2.61), and distance-based ordering (raster-scan parallel FID 5.64 vs 2.61), with larger models mitigating parallel quality loss; supplementary material covers stacking with PyTorch compile (PAR-3B-16x at 0.43s) and conditional-entropy token dependency analysis.

## Practical use

Useful for researchers speeding up visual autoregressive inference: it offers a reordering and attention design directly applicable to standard AR transformers, complete FID/FVD and latency data across model scales on ImageNet and UCF-101, and ablations on parallelism degree, token ordering, and attention patterns, stackable with engineering optimizations like vLLM/compile.

## Evidence and limitations

Results cover class-conditional ImageNet 256x256 images and 128x128, 17-frame UCF-101 videos, with speed measured on a single A100 at batch size 1; FID/FVD are statistical proxies that may not fully reflect visual quality. Parallel video generation along the temporal dimension performed poorly and is left to future work, and the conditional-entropy analysis relies on Gaussian upper-bound approximations, serving only as a trend-level validation.

[Source](https://arxiv.org/pdf/2412.15119)
