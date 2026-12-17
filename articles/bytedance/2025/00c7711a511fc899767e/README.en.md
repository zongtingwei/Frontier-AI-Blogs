# UltraMem: An Ultra-Sparse Architecture for Reducing Memory-Access Overhead

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-12

The blog introduces ByteDance Doubao team's UltraMem. Building on PKM, it splits a single large memory layer into multiple smaller distributed layers with skip-layer connections, improves value retrieval through TDQKR, and uses IVE to expand sparse parameters implicitly. The team reports better performance than MoE at equal parameter and activation counts, 2–6 times faster inference, and cost reductions of up to 83%. At common batch sizes, memory-access cost approaches that of a Dense model with equal computation; the paper had been accepted by ICLR 2025.

## Practical use

It supports comparisons of memory access and scaling among MoE, PKM, and ultra-sparse memory networks in small-batch inference, and offers reference designs for parallel memory access, retrieval scoring, and virtual-to-physical memory mapping.

## Evidence and limitations

The speed and cost figures are team-reported results under specific experimental conditions. Performance advantages were shown mainly at 680M and 1.6B activated parameters, gains saturate as sparsity decreases, and the general speed advantage does not extend to extreme batches of tens of thousands.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)
