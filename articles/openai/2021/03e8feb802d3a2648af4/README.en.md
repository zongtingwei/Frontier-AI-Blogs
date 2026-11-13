# Introducing Triton: Open-source GPU programming for neural networks

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-28

The article introduces Triton 1.0, which simplifies GPU kernel development via Python-like block-level programming and compiler optimizations that automatically handle memory-coalesced access, shared memory management, and scheduling within an SM. OpenAI reported FP16 matrix multiplication matching cuBLAS performance in roughly 25 lines of code, some custom kernels up to twice as efficient as equivalent Torch implementations, and fused softmax demonstrating reduced temporary memory access.

## Practical use

Suitable for researchers writing specialized fused kernels, illustrating how block-level representation, data reuse, and fewer intermediate tensors improve performance.

## Evidence and limitations

The speedups apply to specific kernels and comparison conditions and do not generalize to all tasks. Work partitioning across SMs still requires developer design, and the version at the time did not support CPUs or AMD GPUs.

[Source](https://openai.com/index/triton)
