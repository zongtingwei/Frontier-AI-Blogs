# DiffusionGemma 26B A4B Model Card: Technical Report on a Discrete-Diffusion Multimodal Language Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/0e542d77292d2c7c59bb45c63c86435ea4d1fe910af72f0075584d867a64c59b.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 10 June 2026

The report introduces DiffusionGemma, an open-weights model from Google DeepMind built on a 26B A4B MoE Gemma 4 architecture that replaces per-token autoregression with discrete diffusion: the encoder prefills the prompt and generates a KV cache, and the decoder denoises a 256-token 'canvas' in parallel with bidirectional attention, appending completed canvases to the cache before generating the next block. The model has 25.2B total parameters and 3.8B activated (8 of 128 experts plus 1 shared), 30 layers, up to 256K context, a 262K vocabulary, and accepts text, image (variable aspect ratio and resolution), and video frame inputs. Benchmarks show a clear speed advantage: 15-20 tokens per forward pass on a low-batch H100 FP8 and over 1100 tokens/sec user-side, but most evaluations trail the corresponding autoregressive Gemma 4 26B A4B (e.g., MMLU Pro 77.6% vs 82.6%, AIME 2026 without tools 69.1% vs 88.3%), with HLE without tools the exception (11.0% vs 8.7%). The report also gives best practices: sampling configuration (max 48 denoising steps, entropy bound 0.1, adaptive stopping), thinking-mode control tokens, no retention of past thinking content in multi-turn chat, images placed before text, visual token budgets (70 to 1120), and video up to 60 seconds at 1 frame/sec. Training data covers web, code, math, and images in 140+ languages with a January 2025 cutoff, filtered for CSAM and sensitive data; safety evaluations report notably improved content safety over the previous Gemma generation.

## Practical use

Helps developers decide whether to adopt the model: those needing low-latency, high-throughput local inference can reference its diffusion decoding mechanism and sampling parameters. The document provides directly actionable deployment details (thinking control tokens, multi-turn rules, visual token budgets, modality ordering), and the benchmark tables support speed-vs-capability tradeoff comparisons against the same-size Gemma 4.

## Evidence and limitations

Results are Google's self-reported evaluations based on the instruction-tuned version and the recommended Entropy Bound sampler, with speed data limited to low-batch H100 FP8 settings. Most benchmarks fall below the Gemma 4 26B A4B, no third-party replication is provided, and the model may produce incorrect or outdated information, struggle with nuanced semantics and commonsense reasoning, and reflect training-data biases.

[Source](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)
