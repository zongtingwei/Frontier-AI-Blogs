---
article_id: 03e8feb802d3a2648af4
source_content_hash: 673a1591f6596b8a8b50d9ff84b706865053eaa3e22fa6480bae511703e77375
source_summary_hash: bad0a2f579182ac1ce5e3dd725545bf223790516e0048e7c39a97c1dfe1ff03b
generated_at: '2026-12-19T06:35:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it can be used to write FP16 matrix multiplication kernels that match
  the performance of cuBLAS
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:23+00:00'
  input_hash: 5218bb01555b1c9145955426e2880b1e765f1f5613f73480211758ee5936d329
---

# Introducing Triton 1.0: Open-source Python-like GPU programming for neural networks

The post introduces Triton 1.0, a Python-like open-source GPU programming language that lets researchers without CUDA experience write efficient GPU code. It automatically handles memory coalescing, shared memory management, and intra-SM scheduling (cross-SM scheduling remains manual), exposing intra-instance parallelism via block operations rather than the SIMT model. At the time, researchers had written a ~25-line FP16 matrix multiplication kernel matching cuBLAS performance and kernels up to 2x faster than equivalent Torch implementations, with a fused softmax on A100 outperforming PyTorch v1.9's internal implementation below roughly 32K columns; the architecture centers on an LLVM-based Triton-IR compiled to LLVM-IR and PTX.

## Practical use

Helps developers without CUDA experience quickly write specialized GPU kernels, especially matrix multiplication with fused input/output transforms (e.g., slicing, Leaky ReLU); example code serves as a starting point for learning the Triton programming model (@triton.jit, block operations, pointer-style memory access).

## Evidence and limitations

Performance figures (cuBLAS parity, 2x speedups, A100 softmax results) are OpenAI self-reported tests from that time with conditions not fully given; Triton is not necessarily superior to general libraries, its advantage being simplified specialized kernel development. At release it only supported newer NVIDIA GPUs, not CPU or AMD GPU.

[Source](https://openai.com/index/triton)
