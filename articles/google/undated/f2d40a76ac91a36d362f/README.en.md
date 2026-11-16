# Veo 3 Model Card: Technical Report on a Text-to-Video and Audio Generation System

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/805ca645079c287664890bdea737e22ebc8a66aca6e8f0a03d0ffeca86c4d17f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 13 January 2026

The report describes Veo 3, a generative system that produces high-resolution videos with audio from text prompts or input images. The architecture is latent diffusion, operating on temporal audio latents and spatiotemporal video latents; training data consists of audio, video, and images annotated with text descriptions of varying detail by multiple Gemini models, with filtering of unsafe content, personal information, and semantic deduplication. Training used Google TPUs with JAX and ML Pathways. Evaluation used Meta's MovieGenBench (1,003 video and 527 video+audio prompts) against Meta MovieGen, Kling 2.0, Minimax, and Sora Turbo, plus VBench I2V (355 image+text pairs) for image-to-video against Runway Gen-4 and Kling 2.0 (Pro). Veo 3 achieved the best results in head-to-head human rater preferences, leading especially on overall preference and instruction following. The report also covers safety evaluation, mitigations like SynthID watermarking, and use policy restrictions.

## Practical use

Developers can learn Veo 3's inputs/outputs, architecture, training data handling, evaluation setup and results against major competitors, known limitations (consistency in complex scenes remains challenging), and prohibited uses, helping them assess suitability and compliance boundaries.

## Evidence and limitations

Results are based on Meta's public MovieGenBench and VBench I2V benchmarks plus human rater preference, reflecting the situation at publication (released May 2025, updated January 2026); the report gives no training data size, compute, or specific quantitative scores. Bias testing found a tendency toward lighter skin tones when race is unspecified and semantic bias risks; evidence on self-replication, tool use, and cybersecurity risks is limited, and CBRNE capabilities are limited.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)
