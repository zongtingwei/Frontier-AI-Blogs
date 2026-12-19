# Introducing Triton 1.0: Open-source Python-like GPU programming for neural networks

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-28

The post introduces Triton 1.0, a Python-like open-source GPU programming language that lets researchers without CUDA experience write efficient GPU code. It automatically handles memory coalescing, shared memory management, and intra-SM scheduling (cross-SM scheduling remains manual), exposing intra-instance parallelism via block operations rather than the SIMT model. At the time, researchers had written a ~25-line FP16 matrix multiplication kernel matching cuBLAS performance and kernels up to 2x faster than equivalent Torch implementations, with a fused softmax on A100 outperforming PyTorch v1.9's internal implementation below roughly 32K columns; the architecture centers on an LLVM-based Triton-IR compiled to LLVM-IR and PTX.

## Practical use

Helps developers without CUDA experience quickly write specialized GPU kernels, especially matrix multiplication with fused input/output transforms (e.g., slicing, Leaky ReLU); example code serves as a starting point for learning the Triton programming model (@triton.jit, block operations, pointer-style memory access).

## Evidence and limitations

Performance figures (cuBLAS parity, 2x speedups, A100 softmax results) are OpenAI self-reported tests from that time with conditions not fully given; Triton is not necessarily superior to general libraries, its advantage being simplified specialized kernel development. At release it only supported newer NVIDIA GPUs, not CPU or AMD GPU.

[Source](https://openai.com/index/triton)
