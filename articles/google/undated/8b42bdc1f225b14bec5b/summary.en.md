---
article_id: 8b42bdc1f225b14bec5b
source_content_hash: 2a3bc199d689ad054cf30fdbdd1c60b339c3bfda5c058064b8fe79902a612c52
source_summary_hash: 9e409f909a9de3d4791cecd2d82d94138bffb6a48e9a0f09c994c76ab5e56c0e
generated_at: '2026-11-16T15:51:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generates tokens using discrete diffusion. This open-weights model
  is multimodal
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: 512516372172816cbec544d5398353837a8d557256b94577dc28ffb3feed778c
---

# DiffusionGemma 26B A4B Model Card: Technical Report on a Discrete-Diffusion Multimodal Language Model

The report introduces DiffusionGemma, an open-weights model from Google DeepMind built on a 26B A4B MoE Gemma 4 architecture that replaces per-token autoregression with discrete diffusion: the encoder prefills the prompt and generates a KV cache, and the decoder denoises a 256-token 'canvas' in parallel with bidirectional attention, appending completed canvases to the cache before generating the next block. The model has 25.2B total parameters and 3.8B activated (8 of 128 experts plus 1 shared), 30 layers, up to 256K context, a 262K vocabulary, and accepts text, image (variable aspect ratio and resolution), and video frame inputs. Benchmarks show a clear speed advantage: 15-20 tokens per forward pass on a low-batch H100 FP8 and over 1100 tokens/sec user-side, but most evaluations trail the corresponding autoregressive Gemma 4 26B A4B (e.g., MMLU Pro 77.6% vs 82.6%, AIME 2026 without tools 69.1% vs 88.3%), with HLE without tools the exception (11.0% vs 8.7%). The report also gives best practices: sampling configuration (max 48 denoising steps, entropy bound 0.1, adaptive stopping), thinking-mode control tokens, no retention of past thinking content in multi-turn chat, images placed before text, visual token budgets (70 to 1120), and video up to 60 seconds at 1 frame/sec. Training data covers web, code, math, and images in 140+ languages with a January 2025 cutoff, filtered for CSAM and sensitive data; safety evaluations report notably improved content safety over the previous Gemma generation.

## Practical use

Helps developers decide whether to adopt the model: those needing low-latency, high-throughput local inference can reference its diffusion decoding mechanism and sampling parameters. The document provides directly actionable deployment details (thinking control tokens, multi-turn rules, visual token budgets, modality ordering), and the benchmark tables support speed-vs-capability tradeoff comparisons against the same-size Gemma 4.

## Evidence and limitations

Results are Google's self-reported evaluations based on the instruction-tuned version and the recommended Entropy Bound sampler, with speed data limited to low-batch H100 FP8 settings. Most benchmarks fall below the Gemma 4 26B A4B, no third-party replication is provided, and the model may produce incorrect or outdated information, struggle with nuanced semantics and commonsense reasoning, and reflect training-data biases.

[Source](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)
