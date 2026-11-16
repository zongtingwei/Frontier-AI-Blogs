# COMET: Open-Sourced MoE Communication Optimization for Large-Scale Deployment

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-10

The Doubao (Seed) team presents COMET, which reduces communication waits in distributed MoE training through shared-tensor decomposition and rescheduling, fine-grained computation-communication overlap, thread-block isolation, and dynamic load balancing. The blog reports up to 1.96× single-layer speedup and 1.71× average end-to-end efficiency improvement, plus a 31.8%–44.4% forward-latency reduction for Mixtral-8x7B and Qwen2-MoE in an eight-H800 experiment.

## Practical use

It is useful for studying or implementing MoE training systems with TP, EP, and hybrid parallelism, including token-level overlap, NVSHMEM/CUTLASS integration, and plug-and-play deployment.

## Evidence and limitations

The speed results depend on particular models, hardware, inputs, and parallel configurations. GPU-hour savings in production clusters are team-reported and should not be extrapolated directly to other environments. Actual compatibility and performance of the open-source code require independent testing.

[Source](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
