# Gemma 4 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/c26b53e38d8c0eaf7efb55bdf2e718114c29e4cba2fdde9d702538cf845b3e25.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 2 April 2026

Google DeepMind's Gemma 4 is an open-source multimodal model family under Apache 2.0, with pretrained and instruction-tuned variants in five sizes: E2B (2.3B effective), E4B (4.5B), 12B Unified, 26B A4B MoE (25.2B total, 3.8B active), and 31B Dense. Models accept text and image input (audio on E2B, E4B, and 12B) and generate text, with 128K context on small models, 256K on mid-size, a 262K vocabulary, and pretraining data in 140+ languages with a January 2025 cutoff. The architecture alternates local sliding-window and global attention (with unified KV and Proportional RoPE on global layers), uses Per-Layer Embeddings for on-device efficiency in small models, and an encoder-free unified 12B that projects image patches and audio waveforms directly into embedding space; all models support configurable thinking mode, a system role, and function calling. Benchmarks for instruction-tuned models show 31B at MMLU Pro 85.2%, AIME 2026 no-tools 89.2%, LiveCodeBench v6 80.0%, GPQA Diamond 84.3%, and MMMU Pro 76.9%, with MoE inference speed near 4B-parameter scale; best practices cover sampling (temperature 1.0, top_p 0.95, top_k 64), visual token budgets (70–1120), 30-second audio, and video at 1 fps up to 60 seconds. Safety evaluations across categories including CSAM and dangerous content reportedly show significant improvement over Gemma 3 with low over-refusal rates.

## Practical use

Developers can use the card to choose a deployment size (phone to server), configure thinking mode and sampling parameters, tune visual token budgets per task, and compare sizes across reasoning, coding, vision, and long-context benchmarks.

## Evidence and limitations

Capability varies widely by size, with small models scoring much lower on hard benchmarks like HLE and AIME; audio is limited to E2B, E4B, and 12B and capped at 30 seconds. Benchmark results are for instruction-tuned models on specific datasets, the safety and performance numbers are Google's own reported evaluations, and the scale and composition of the training data are not disclosed.

[Source](https://ai.google.dev/gemma/docs/core/model_card_4)
