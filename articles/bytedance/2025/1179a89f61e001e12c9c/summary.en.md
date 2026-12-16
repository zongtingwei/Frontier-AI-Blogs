---
article_id: 1179a89f61e001e12c9c
source_content_hash: 6c18738bcac93b8fd04f2e7053856171e94a0410fd9f37e49ecad65cbc3ca9ab
source_summary_hash: 3d833d97f3fefce4bd2b009796bf8a741f00448e934ac993da302e589dddd3eb
generated_at: '2026-12-16T04:24:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the largest UltraMem we train has 20 million memory slots
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:01+00:00'
  input_hash: b6607767a616041fcaa9c4c2a8979864e1d85bf4e21726fcd2d5753197e3a17c
---

# UltraMem: Ultra-Sparse Memory Network

This ICLR 2025 technical report introduces UltraMem, an ultra-sparse memory-layer architecture built on Product Key Memory (PKM) that scales language model parameters without increasing inference memory-access cost. Improvements include removing Softmax, splitting large memory tables across Transformer layers, Tucker-decomposed query-key retrieval (TDQKR), implicit value expansion (IVE), multi-core scoring (MCS), query/key LayerNorm, improved initialization, and value learning rate decay. Trained on 1 trillion RedPajama tokens and benchmarked at 151M, 680M, and 1.6B scales against fine-grained MoE and PKM baselines, UltraMem-1.6B-x12 (12x the dense sparse parameters) achieves validation loss 2.24, beating MoE (2.30) and PKM (2.34) at matched parameters and compute, and can match a 6.5B dense model; at batch size 64 it is up to ~6x faster than the matched MoE and near dense-model speed, and inference time is nearly constant as sparse parameters grow exponentially (up to 20 million memory slots). Ablations show value learning rate decay and half vdim+proj (each -0.022 validation loss) contribute most, followed by IVE (-0.017); parallel training schemes for memory tables under Megatron are also provided.

## Practical use

Useful for understanding sparse-memory-layer architectures as an alternative to MoE for parameter scaling; its ablations and parallelism analysis directly inform the design of large sparse modules, and the inference speed and memory-access comparisons help evaluate deployment trade-offs.

## Evidence and limitations

Experiments are limited to the reported scales (up to ~21B sparse parameters and 20 million memory slots) and RedPajama/C4 settings; extrapolation to larger scales or billion-slot memories is unverified. Inference speed data depends on a specific A100-SXM-80GB configuration (decode length 1, key/value cache 2048) and batch size, and scaling claims are inferred from training loss and benchmarks rather than demonstrated universally.

[Source](https://arxiv.org/pdf/2411.12364)
