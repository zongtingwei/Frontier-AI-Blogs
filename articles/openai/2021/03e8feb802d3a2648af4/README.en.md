# Introducing Triton: Open-source GPU programming for neural networks

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-28

The blog introduces Triton 1.0, an open-source Python-like programming language and compiler that lets researchers without CUDA experience write efficient GPU code. Built on Triton-IR (an LLVM intermediate representation), it automatically handles memory coalescing, shared memory management, and intra-SM scheduling, leaving only inter-SM scheduling to developers. The company claims its FP16 matrix multiplication kernel achieves performance comparable to cuBLAS in roughly 25 lines of code, and its fused softmax and other kernels run up to 2x faster than equivalent Torch implementations.

## Practical use

Useful for understanding how Triton divides work with CUDA (with a comparison table of automated versus manual optimizations), the compilation principles behind its blocked program representation, and example code for fused softmax and matrix multiplication kernels—helpful when deciding whether to write custom fused GPU kernels in Triton.

## Evidence and limitations

At the time it only supported recent NVIDIA GPUs, not CPUs or AMD GPUs. The performance figures are company-reported results on an A100 (fused softmax tested with M=4096, Torch v1.9), not independent third-party benchmarks, and the claim that kernels approach expert-level performance in most cases is the company's own statement.

[Source](https://openai.com/index/triton)
