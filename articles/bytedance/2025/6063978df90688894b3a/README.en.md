# COMET Open-Sourced: Fine-Grained Computation-Communication Overlap for MoE

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-10

COMET uses shared-tensor decomposition and computation rescheduling to align MoE computation and communication at Token granularity, while thread-block isolation and dynamic load balancing reduce pipeline bubbles. The team reports 31.8%–44.4% lower end-to-end forward latency for models including Mixtral-8x7B and Qwen2-MoE on an eight-GPU H800 cluster, and average single-layer speedups of 1.28×–2.37×. Its core C++/CUDA and Python code was open-sourced at the time, with support for TP, EP, and hybrid parallelism and potential combination with DualPipe and UltraMem.

## Practical use

The work provides an implementation reference for operator fusion, NVSHMEM communication, GPU thread-block resource allocation, and communication hiding across parallel strategies in large-scale MoE training.

## Evidence and limitations

The speedups, millions of GPU hours saved, and deployment across tens of thousands of GPUs are team-reported. Results depend on models, inputs, parallel strategies, and environments such as NVLink or PCIe; the MLSys 2025 scores of 5/5/5/4 do not guarantee universal production gains.

[Source](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
