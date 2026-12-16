# Comet: Fine-grained Computation-Communication Overlapping for Mixture-of-Experts

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/7658333b15614270d63af72d3aceb81b86e628a8962e956cdaac9c03b434c957.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-04

A technical report from ByteDance Seed and Shanghai Jiao Tong University introduces Comet, an MoE execution system addressing high communication overhead in distributed MoE—on 8 H800 GPUs with Megatron-LM, inter-device communication averaged 47% of forward-pass execution time in popular MoE models. Comet's two core designs are: (1) dependency resolution via shared tensor decomposition, splitting tensors along the M or N dimensions and reordering computation (e.g., sorting tokens by source rank, executing GroupGEMM by columns) to enable fine-grained overlap despite token-level communication versus tile-level GEMM granularity mismatch and dynamic-routing load imbalance; and (2) adaptive workload allocation using thread block specialization within a fused kernel, dynamically selecting the optimal compute-to-communication block ratio based on pre-profiled metadata. Implemented in ~12k lines of C++/CUDA and 2k lines of Python, integrated into Megatron-LM with NVSHMEM for fine-grained communication and CUTLASS for GEMM kernels, it was evaluated on H800 and L20 clusters with Mixtral-8x7B, Qwen2-MoE, and Phi-3.5-MoE across parallel strategies and input lengths: 1.96x single-layer MoE speedup (1.28–2.37x versus baselines in single-layer experiments), 1.71x average end-to-end speedup, latency reductions of 34.1%, 42.6%, 44.4%, and 31.8% versus Megatron-Cutlass, Megatron-TE, FasterMoE, and Tutel, and 86.5% average communication latency hidden (versus 29.2% for FasterMoE and 68.6% for Tutel). The report claims Comet is deployed on a production cluster of tens of thousands of GPUs for MoE training and inference, saving millions of GPU hours, with open-sourcing planned.

## Practical use

Useful for understanding system design approaches to computation-communication overlap in distributed MoE: shared tensor decomposition and reordering for dependency analysis, adaptive thread block allocation within fused kernels, and engineering details on Megatron-LM (NVSHMEM, CUTLASS, pre-compiled kernels, metadata-based selection). The single-layer and end-to-end speedup figures can serve as comparison baselines for MoE system optimization.

## Evidence and limitations

Results are based on specific test environments (8-GPU H800 NVLink cluster with CUDA 12.3 and NVSHMEM 2.11, plus a lower-bandwidth 8-GPU L20 PCIe cluster) and three open-source MoE models; gains on other hardware, topologies, models, or at larger scale are not verified in the report. The production GPU-hour savings are author-reported without independent verification, and communication buffer sizes grow with M×N, so memory overhead must be assessed per configuration.

[Source](https://arxiv.org/pdf/2502.19811)
