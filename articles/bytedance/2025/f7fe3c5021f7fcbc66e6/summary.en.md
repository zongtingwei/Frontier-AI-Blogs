---
article_id: f7fe3c5021f7fcbc66e6
source_content_hash: f0c4e3205ca392b4a76ed46a661e67558da98496043dbf5f7a6b41f451284727
source_summary_hash: 0f7d46843f616340b0b985f81bde3ebced9d4e087e46ad250ef266e8f034d844
generated_at: '2026-12-16T04:07:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves an inference speed of 2,146 token/s over H20 GPUs while maintaining
  competitive
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: eab552c7a6008da4d7525b00bff155704c521ad6b43cbb9293283434e0f05e5d
---

# Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference

Seed Diffusion Preview, released by ByteDance Seed with Tsinghua AIR, is a discrete-diffusion code-focused LLM using Seed Coder's data pipeline and a standard dense Transformer. Training features a two-stage curriculum (mask-style noising for 80% of steps, then edit-style Levenshtein-controlled noising for the last 20%), constrained-order trajectory distillation fine-tuning selected via ELBO, and on-policy learning targeting trajectory length with a model-based verifier for sampling convergence. Inference uses block-level parallel diffusion sampling with KV cache and system optimizations, reaching 2,146 token/s on H20 GPUs—well above the compared Mercury Coder and Gemini Diffusion—while reported evaluations across benchmarks like HumanEval, MBPP, BigCodeBench, LiveCodeBench, CanItEdit, and others show quality on par with same-scale autoregressive models, a new speed-quality Pareto frontier, and improved editing (CanItEdit pass@1 54.3).

## Practical use

Provides a complete technical recipe for deploying discrete diffusion LLMs in code generation, including the two-stage noising design, trajectory distillation, on-policy acceleration, and block-parallel inference with ablations—reusable for diffusion LM training and inference-speed research, with tables usable for comparison against autoregressive code models.

## Evidence and limitations

Speed comparisons are not on equal footing: Mercury Coder was tested on proprietary data on H100s, Gemini Diffusion's speed is from mixed tasks on unknown hardware, and benchmark speeds may benefit from format-constrained system prompts. The model is an experimental Preview limited to code tasks (no LongCoT reasoning components), and the editing scores are self-reported, so generalization and scaling behavior remain to be verified.

[Source](https://arxiv.org/pdf/2508.02193)
