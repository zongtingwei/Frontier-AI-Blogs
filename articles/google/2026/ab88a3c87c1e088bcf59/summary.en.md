---
article_id: ab88a3c87c1e088bcf59
source_content_hash: 73fea0c7c2c159476138cdea8dbc7898b04c6381bfef79236640be2589f0f4a8
source_summary_hash: 5e816d08198ba20f203c969e92f3c870bbbcf55754298b26d5e8c1bb5c19e6a4
generated_at: '2026-11-16T11:20:28+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Instead, it generates entire blocks of text simultaneously, delivering
  up to 4x faster text generation on GPUs.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:28+00:00'
  input_hash: cef8791ff61f28c22334a89db09eb8a38b047a5079eee1b4a83f77f9e4b0462e
---

# DiffusionGemma: Faster Local Text Generation Through Text Diffusion

The blog introduces DiffusionGemma as an experimental open model under Apache 2.0, with 26B total MoE parameters and 3.8B active during inference. It generates 256 tokens in parallel and iteratively refines them. Google reports up to 4x faster generation on dedicated GPUs, exceeding 1,000 tokens/s on one H100 and 700 tokens/s on an RTX 5090, with quantized versions fitting within 18GB of VRAM. Bidirectional attention targets tasks such as in-line editing and code infilling, while an Unsloth example demonstrates Sudoku fine-tuning.

## Practical use

It provides a reference for evaluating local, low-concurrency interactive generation, rapid iteration, nonlinear text tasks, and deployment or fine-tuning with tools including MLX, vLLM, and Transformers.

## Evidence and limitations

The speed figures are official results for specified hardware. Overall output quality is below standard Gemma 4; benefits diminish in high-QPS cloud serving and costs may rise, so Google recommends standard Gemma 4 when maximum quality is required.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation)
