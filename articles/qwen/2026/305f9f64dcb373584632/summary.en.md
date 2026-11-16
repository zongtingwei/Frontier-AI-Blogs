---
article_id: 305f9f64dcb373584632
source_content_hash: bef8a2808275b87ff2b5254e67edebeb572a082213a60631dce550ec6efd8954
source_summary_hash: 2f21ce349655946e4a67cc41e101d2c35011218d433bb687c4d57b4b66f8142f
generated_at: '2026-11-16T08:45:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieving 2-3× forward speedup and 2× backward speedup
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:46+00:00'
  input_hash: b539d49157cb2320831a8ed6888da6be83709ec41e978ea7a89efdac8326bac7
---

# FlashQLA: CP-/Backward-Friendly Fused Linear Attention Kernels for GDN

Qwen has open-sourced FlashQLA, a TileLang-based kernel library optimizing fused operators for the forward and backward passes of Gated Delta Network (GDN) chunked prefill. The team reports 2-3x forward and 2x backward speedups over FLA Triton kernels on NVIDIA Hopper, uses gated exponential decay for in-card automatic context parallelism (AutoCP), and replaces M-matrix correction computation on some linear attention heads using a 6-8 chunk warmup. The kernels use warpgroup specialization, overlapping data movement with Tensor Core/CUDA Core computation across a producer and three consumer warpgroups via shared memory and mbarriers.

## Practical use

Useful for accelerating training and inference of the GDN layers in Qwen3-Next/Qwen3.5/Qwen3.6 models, especially for pretraining, edge-side small models, long sequences, and TP-sharded settings; the repo offers an FLA-signature-compatible high-level API and variable-length sequence support.

## Evidence and limitations

Performance numbers are official results measured on H200 with specific head-count and sequence-length configurations, requiring SM90, CUDA 12.8+, and PyTorch 2.8+. AutoCP only activates under conditions such as batch_size x num_heads <= 40 or <= 56 with seq_len >= 8192, and the warmup scheme rests on the observation that 60-80% of linear attention heads in real data exhibit gated decay.

[Source](https://qwen.ai/blog?id=flashqla)
