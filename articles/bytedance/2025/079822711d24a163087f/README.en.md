# VeOmni: Scaling Any Modality Model Training with Model-Centric Distributed Recipe Zoo

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/0ec84abdbbc84a4510f42e38eef94c67f894ea2e1f2c09e676a151c8390472d6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-08-04

ByteDance Seed's VeOmni is a modular training framework for omni-modal LLMs built around model-centric distributed recipes that decouple model definition from parallelism logic. Using a unified DeviceMesh abstraction and high-level ParallelPlan API, it composes FSDP/HSDP, sequence parallelism (DeepSpeed-Ulysses-based, with Async-Ulysses overlapping communication and computation), and expert parallelism into composable n-dimensional parallelism, with an encoder–foundation–decoder architecture so new modality encoders/decoders can be added without modifying parallel code. System features include dynamic batch packing, liger-kernel and FlashAttention operators, per-layer recomputation with activation/optimizer offloading, ByteCheckpoint distributed checkpointing, and meta-device initialization. Experiments on 8–128 GPUs with Qwen2-VL 7B/72B dense models and a 30B MoE omni-modal model based on Qwen3-30B-A3B: the 7B model supports up to 192K context (61.5% MFU), the 72B supports 96K (54.82% MFU), and the 30B MoE model uses 3D parallelism (FSDP+SP+EP) on 128 GPUs to support 160K context, with reported throughput exceeding 2,800 tokens/sec/GPU. Appendix comparisons with TorchTitan on text training show VeOmni achieves higher throughput and memory efficiency across multiple lengths and parallel configurations, and handles long-sequence and MoE settings where TorchTitan runs out of memory.

## Practical use

Useful for understanding engineering design and parallelism-strategy composition for omni-modal LLM distributed training; the ParallelPlan API, long-sequence training approach, and TorchTitan comparison benchmarks serve as references when building or extending multimodal training pipelines. The framework code is open-sourced on GitHub for reproducibility.

## Evidence and limitations

Throughput and MFU figures are self-reported by the technical report, evaluated only on 8–128 GPUs, 7B–72B models, and specific datasets; MFU depends on their FLOPs computation method. Convergence experiments show only loss curves for three models with no downstream task comparisons; the TorchTitan comparison is limited to text training; published August 2025, figures like 2,800 tokens/sec/GPU correspond to specific configurations and may not represent other scales or hardware.

[Source](https://arxiv.org/pdf/2508.02317)
