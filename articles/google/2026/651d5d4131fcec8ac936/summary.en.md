---
article_id: 651d5d4131fcec8ac936
source_content_hash: d41b8f27abf962d8c73f3f40522eb3833f310d7fa4d0ee0695c428170d2290e8
source_summary_hash: 86a9f4a180c67cc023d89594f58c86d65af118581a5b6a2e8687be855f327237
generated_at: '2026-11-16T11:26:35+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Built on the Gemma 4 architecture and released under a commercially
  permissive Apache 2.0 license
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:26:35+00:00'
  input_hash: 650f278299515cd2d33f8446a195da14b0bb7ee55025980ca0b9c159c5e7b9a3
---

# EmbeddingGemma 2: A Lightweight Multimodal Embedding Model for On-Device Use

EmbeddingGemma 2 is based on Gemma 4 and released under Apache 2.0. Its 740M parameters place text, code, images, video, and audio in a shared space; text-only workloads can use 270M parameters, with optional vision and audio encoders. MRL truncates 768-dimensional vectors down to 128 dimensions for up to 6x storage reduction, while the 8K context handles up to 5.5 minutes of audio, 29 images, or 58 video frames. Google reports MTEB Code rising from 68.76 to 78.68 and quantized active memory as low as about 191MB for text-only weights and 567MB for the full model on a Pixel 11 Pro.

## Practical use

It supports offline cross-modal search, local codebase indexing, media-moment retrieval, classification and routing, and lower-memory on-device RAG with Gemma 4 through a shared tokenizer and audio encoder.

## Evidence and limitations

Benchmark and memory figures are official results under specific quantization, device, and task settings and cannot be generalized to all hardware or retrieval scenarios. Model Garden availability was still forthcoming at the time.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2)
