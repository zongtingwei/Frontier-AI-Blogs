# FlashQLA: CP-/Backward-Friendly Fused Linear Attention Kernels for GDN

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-28

Qwen has open-sourced FlashQLA, a TileLang-based kernel library optimizing fused operators for the forward and backward passes of Gated Delta Network (GDN) chunked prefill. The team reports 2-3x forward and 2x backward speedups over FLA Triton kernels on NVIDIA Hopper, uses gated exponential decay for in-card automatic context parallelism (AutoCP), and replaces M-matrix correction computation on some linear attention heads using a 6-8 chunk warmup. The kernels use warpgroup specialization, overlapping data movement with Tensor Core/CUDA Core computation across a producer and three consumer warpgroups via shared memory and mbarriers.

## Practical use

Useful for accelerating training and inference of the GDN layers in Qwen3-Next/Qwen3.5/Qwen3.6 models, especially for pretraining, edge-side small models, long sequences, and TP-sharded settings; the repo offers an FLA-signature-compatible high-level API and variable-length sequence support.

## Evidence and limitations

Performance numbers are official results measured on H200 with specific head-count and sequence-length configurations, requiring SM90, CUDA 12.8+, and PyTorch 2.8+. AutoCP only activates under conditions such as batch_size x num_heads <= 40 or <= 56 with seq_len >= 8192, and the warmup scheme rests on the observation that 60-80% of linear attention heads in real data exhibit gated decay.

[Source](https://qwen.ai/blog?id=flashqla)
