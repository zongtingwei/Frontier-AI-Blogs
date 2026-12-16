---
article_id: 80ca6493133c4f56a8ae
source_content_hash: 7573138874a7f1068f1a32665aff7bc18be007053a76907918dcff94c20df1a7
source_summary_hash: a4d4453eafbea9288dce2fee8b571e5501b02bc600ef701b5774295b3a04ef33
generated_at: '2026-12-16T04:24:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Comet achieves 1.96× speedup in a single MoE layer and 1.71× speedup
  in the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:02+00:00'
  input_hash: 388907a23d74e717da16d735e81f831db4d8b9d14bb10d8af36e493c6847c2e7
---

# Comet: Fine-grained Computation-Communication Overlapping for Mixture-of-Experts

A technical report from ByteDance Seed and Shanghai Jiao Tong University introduces Comet, an MoE execution system addressing high communication overhead in distributed MoE—on 8 H800 GPUs with Megatron-LM, inter-device communication averaged 47% of forward-pass execution time in popular MoE models. Comet's two core designs are: (1) dependency resolution via shared tensor decomposition, splitting tensors along the M or N dimensions and reordering computation (e.g., sorting tokens by source rank, executing GroupGEMM by columns) to enable fine-grained overlap despite token-level communication versus tile-level GEMM granularity mismatch and dynamic-routing load imbalance; and (2) adaptive workload allocation using thread block specialization within a fused kernel, dynamically selecting the optimal compute-to-communication block ratio based on pre-profiled metadata. Implemented in ~12k lines of C++/CUDA and 2k lines of Python, integrated into Megatron-LM with NVSHMEM for fine-grained communication and CUTLASS for GEMM kernels, it was evaluated on H800 and L20 clusters with Mixtral-8x7B, Qwen2-MoE, and Phi-3.5-MoE across parallel strategies and input lengths: 1.96x single-layer MoE speedup (1.28–2.37x versus baselines in single-layer experiments), 1.71x average end-to-end speedup, latency reductions of 34.1%, 42.6%, 44.4%, and 31.8% versus Megatron-Cutlass, Megatron-TE, FasterMoE, and Tutel, and 86.5% average communication latency hidden (versus 29.2% for FasterMoE and 68.6% for Tutel). The report claims Comet is deployed on a production cluster of tens of thousands of GPUs for MoE training and inference, saving millions of GPU hours, with open-sourcing planned.

## Practical use

Useful for understanding system design approaches to computation-communication overlap in distributed MoE: shared tensor decomposition and reordering for dependency analysis, adaptive thread block allocation within fused kernels, and engineering details on Megatron-LM (NVSHMEM, CUTLASS, pre-compiled kernels, metadata-based selection). The single-layer and end-to-end speedup figures can serve as comparison baselines for MoE system optimization.

## Evidence and limitations

Results are based on specific test environments (8-GPU H800 NVLink cluster with CUDA 12.3 and NVSHMEM 2.11, plus a lower-bandwidth 8-GPU L20 PCIe cluster) and three open-source MoE models; gains on other hardware, topologies, models, or at larger scale are not verified in the report. The production GPU-hour savings are author-reported without independent verification, and communication buffer sizes grow with M×N, so memory overhead must be assessed per configuration.

[Source](https://arxiv.org/pdf/2502.19811)
