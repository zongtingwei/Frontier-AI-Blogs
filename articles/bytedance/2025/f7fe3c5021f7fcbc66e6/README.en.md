# Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/05f89e9351579152a37bafdbf53c4921c027d8ddaa9276420eaf99f8d386fc56.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-06

Seed Diffusion Preview, released by ByteDance Seed with Tsinghua AIR, is a discrete-diffusion code-focused LLM using Seed Coder's data pipeline and a standard dense Transformer. Training features a two-stage curriculum (mask-style noising for 80% of steps, then edit-style Levenshtein-controlled noising for the last 20%), constrained-order trajectory distillation fine-tuning selected via ELBO, and on-policy learning targeting trajectory length with a model-based verifier for sampling convergence. Inference uses block-level parallel diffusion sampling with KV cache and system optimizations, reaching 2,146 token/s on H20 GPUs—well above the compared Mercury Coder and Gemini Diffusion—while reported evaluations across benchmarks like HumanEval, MBPP, BigCodeBench, LiveCodeBench, CanItEdit, and others show quality on par with same-scale autoregressive models, a new speed-quality Pareto frontier, and improved editing (CanItEdit pass@1 54.3).

## Practical use

Provides a complete technical recipe for deploying discrete diffusion LLMs in code generation, including the two-stage noising design, trajectory distillation, on-policy acceleration, and block-parallel inference with ablations—reusable for diffusion LM training and inference-speed research, with tables usable for comparison against autoregressive code models.

## Evidence and limitations

Speed comparisons are not on equal footing: Mercury Coder was tested on proprietary data on H100s, Gemini Diffusion's speed is from mixed tasks on unknown hardware, and benchmark speeds may benefit from format-constrained system prompts. The model is an experimental Preview limited to code tasks (no LongCoT reasoning components), and the editing scores are self-reported, so generalization and scaling behavior remain to be verified.

[Source](https://arxiv.org/pdf/2508.02193)
