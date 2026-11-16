# UltraMem Ultra-Sparse Architecture Reduces MoE Inference Cost

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-12

The ByteDance Doubao team introduces UltraMem, an ultra-sparse model that extends the PKM sparse-memory design through architectural changes, improved value retrieval, and implicit parameter expansion. The blog reports 2×–6× faster inference and up to 83% lower inference cost than MoE under matched parameter and activation conditions, with better performance at some model scales; the paper was accepted by ICLR 2025.

## Practical use

It provides an architectural reference for latency-sensitive inference, code completion, and scalable sparse models, particularly multi-layer memory, TDQKR retrieval, and Implicit Value Expansion.

## Evidence and limitations

The results come from the experiments and comparison settings described in the blog and cannot be directly generalized to every batch size, hardware platform, or task. The post also identifies open issues in sparse-parameter optimization and activation strategies, especially at extremely large batch sizes.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)
