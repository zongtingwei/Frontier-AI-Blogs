---
article_id: f2d40a76ac91a36d362f
source_content_hash: 4b893bd07bfe4f5405af41e903d62cd8d15d5d36c3fa9ad63f6a91ba61336dbc
source_summary_hash: 1adb93746be87aceeaa128d62b4c9565a284958df6e620faef9e2ff2d8c88d44
generated_at: '2026-11-16T15:51:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Veo 3 achieved state-of-the-art results in head-to-head comparisons
  of outputs by human raters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 209822dcabdd0aca4f0eca443c48a87ec3ad42746ae66a7a9c7a593b8e6247d7
---

# Veo 3 Model Card: Technical Report on a Text-to-Video and Audio Generation System

The report describes Veo 3, a generative system that produces high-resolution videos with audio from text prompts or input images. The architecture is latent diffusion, operating on temporal audio latents and spatiotemporal video latents; training data consists of audio, video, and images annotated with text descriptions of varying detail by multiple Gemini models, with filtering of unsafe content, personal information, and semantic deduplication. Training used Google TPUs with JAX and ML Pathways. Evaluation used Meta's MovieGenBench (1,003 video and 527 video+audio prompts) against Meta MovieGen, Kling 2.0, Minimax, and Sora Turbo, plus VBench I2V (355 image+text pairs) for image-to-video against Runway Gen-4 and Kling 2.0 (Pro). Veo 3 achieved the best results in head-to-head human rater preferences, leading especially on overall preference and instruction following. The report also covers safety evaluation, mitigations like SynthID watermarking, and use policy restrictions.

## Practical use

Developers can learn Veo 3's inputs/outputs, architecture, training data handling, evaluation setup and results against major competitors, known limitations (consistency in complex scenes remains challenging), and prohibited uses, helping them assess suitability and compliance boundaries.

## Evidence and limitations

Results are based on Meta's public MovieGenBench and VBench I2V benchmarks plus human rater preference, reflecting the situation at publication (released May 2025, updated January 2026); the report gives no training data size, compute, or specific quantitative scores. Bias testing found a tendency toward lighter skin tones when race is unspecified and semantic bias risks; evidence on self-replication, tool use, and cybersecurity risks is limited, and CBRNE capabilities are limited.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)
