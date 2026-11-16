# DiffusionGemma: Faster Local Text Generation Through Text Diffusion

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-10

The blog introduces DiffusionGemma as an experimental open model under Apache 2.0, with 26B total MoE parameters and 3.8B active during inference. It generates 256 tokens in parallel and iteratively refines them. Google reports up to 4x faster generation on dedicated GPUs, exceeding 1,000 tokens/s on one H100 and 700 tokens/s on an RTX 5090, with quantized versions fitting within 18GB of VRAM. Bidirectional attention targets tasks such as in-line editing and code infilling, while an Unsloth example demonstrates Sudoku fine-tuning.

## Practical use

It provides a reference for evaluating local, low-concurrency interactive generation, rapid iteration, nonlinear text tasks, and deployment or fine-tuning with tools including MLX, vLLM, and Transformers.

## Evidence and limitations

The speed figures are official results for specified hardware. Overall output quality is below standard Gemma 4; benefits diminish in high-QPS cloud serving and costs may rise, so Google recommends standard Gemma 4 when maximum quality is required.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation)
