---
article_id: fc87bfb1eae70784e558
source_content_hash: 5ca31cfd2b30c74142590ec519fdeb54d302ec67f1c40a1a558c347c4ab82077
source_summary_hash: 74c010ab89e1d32a537e84067310990588e7ee2fdc55af306a44720ea3d41624
generated_at: '2026-11-24T06:26:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemma 4 models are multimodal, handling text and image input (with
  audio supported on E2B, E4B, and 12B models) and generating text output
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:06+00:00'
  input_hash: 204d88996b95f2a1699e1a9fdcccc2ba782ad8227ed117e9a6db32c986d701c6
---

# Gemma 4 Model Card

Google DeepMind's Gemma 4 is an open-source multimodal model family under Apache 2.0, with pretrained and instruction-tuned variants in five sizes: E2B (2.3B effective), E4B (4.5B), 12B Unified, 26B A4B MoE (25.2B total, 3.8B active), and 31B Dense. Models accept text and image input (audio on E2B, E4B, and 12B) and generate text, with 128K context on small models, 256K on mid-size, a 262K vocabulary, and pretraining data in 140+ languages with a January 2025 cutoff. The architecture alternates local sliding-window and global attention (with unified KV and Proportional RoPE on global layers), uses Per-Layer Embeddings for on-device efficiency in small models, and an encoder-free unified 12B that projects image patches and audio waveforms directly into embedding space; all models support configurable thinking mode, a system role, and function calling. Benchmarks for instruction-tuned models show 31B at MMLU Pro 85.2%, AIME 2026 no-tools 89.2%, LiveCodeBench v6 80.0%, GPQA Diamond 84.3%, and MMMU Pro 76.9%, with MoE inference speed near 4B-parameter scale; best practices cover sampling (temperature 1.0, top_p 0.95, top_k 64), visual token budgets (70–1120), 30-second audio, and video at 1 fps up to 60 seconds. Safety evaluations across categories including CSAM and dangerous content reportedly show significant improvement over Gemma 3 with low over-refusal rates.

## Practical use

Developers can use the card to choose a deployment size (phone to server), configure thinking mode and sampling parameters, tune visual token budgets per task, and compare sizes across reasoning, coding, vision, and long-context benchmarks.

## Evidence and limitations

Capability varies widely by size, with small models scoring much lower on hard benchmarks like HLE and AIME; audio is limited to E2B, E4B, and 12B and capped at 30 seconds. Benchmark results are for instruction-tuned models on specific datasets, the safety and performance numbers are Google's own reported evaluations, and the scale and composition of the training data are not disclosed.

[Source](https://ai.google.dev/gemma/docs/core/model_card_4)
