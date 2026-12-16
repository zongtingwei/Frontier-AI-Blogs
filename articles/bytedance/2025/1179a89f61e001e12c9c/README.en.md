# UltraMem: Ultra-Sparse Memory Network

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/e1f1689dc92c57cebf2df8a6abe62373777b8fe8feca6d4fdd3e37c8a08e5ef8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-06

This ICLR 2025 technical report introduces UltraMem, an ultra-sparse memory-layer architecture built on Product Key Memory (PKM) that scales language model parameters without increasing inference memory-access cost. Improvements include removing Softmax, splitting large memory tables across Transformer layers, Tucker-decomposed query-key retrieval (TDQKR), implicit value expansion (IVE), multi-core scoring (MCS), query/key LayerNorm, improved initialization, and value learning rate decay. Trained on 1 trillion RedPajama tokens and benchmarked at 151M, 680M, and 1.6B scales against fine-grained MoE and PKM baselines, UltraMem-1.6B-x12 (12x the dense sparse parameters) achieves validation loss 2.24, beating MoE (2.30) and PKM (2.34) at matched parameters and compute, and can match a 6.5B dense model; at batch size 64 it is up to ~6x faster than the matched MoE and near dense-model speed, and inference time is nearly constant as sparse parameters grow exponentially (up to 20 million memory slots). Ablations show value learning rate decay and half vdim+proj (each -0.022 validation loss) contribute most, followed by IVE (-0.017); parallel training schemes for memory tables under Megatron are also provided.

## Practical use

Useful for understanding sparse-memory-layer architectures as an alternative to MoE for parameter scaling; its ablations and parallelism analysis directly inform the design of large sparse modules, and the inference speed and memory-access comparisons help evaluate deployment trade-offs.

## Evidence and limitations

Experiments are limited to the reported scales (up to ~21B sparse parameters and 20 million memory slots) and RedPajama/C4 settings; extrapolation to larger scales or billion-slot memories is unverified. Inference speed data depends on a specific A100-SXM-80GB configuration (decode length 1, key/value cache 2048) and batch size, and scaling claims are inferred from training loss and benchmarks rather than demonstrated universally.

[Source](https://arxiv.org/pdf/2411.12364)
