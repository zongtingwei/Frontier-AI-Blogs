# EmbeddingGemma 2: A Lightweight Multimodal Embedding Model for On-Device Use

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-06

EmbeddingGemma 2 is based on Gemma 4 and released under Apache 2.0. Its 740M parameters place text, code, images, video, and audio in a shared space; text-only workloads can use 270M parameters, with optional vision and audio encoders. MRL truncates 768-dimensional vectors down to 128 dimensions for up to 6x storage reduction, while the 8K context handles up to 5.5 minutes of audio, 29 images, or 58 video frames. Google reports MTEB Code rising from 68.76 to 78.68 and quantized active memory as low as about 191MB for text-only weights and 567MB for the full model on a Pixel 11 Pro.

## Practical use

It supports offline cross-modal search, local codebase indexing, media-moment retrieval, classification and routing, and lower-memory on-device RAG with Gemma 4 through a shared tokenizer and audio encoder.

## Evidence and limitations

Benchmark and memory figures are official results under specific quantization, device, and task settings and cannot be generalized to all hardware or retrieval scenarios. Model Garden availability was still forthcoming at the time.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2)
