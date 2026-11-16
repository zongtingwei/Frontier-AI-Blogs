---
article_id: 4c2af7ecd656eae202d1
source_content_hash: 8f000a03c1a47d5a0526710a65344a81610b607813f092eceaab9cf8dbcd56a3
source_summary_hash: ffcb765e36256a5a9f1fa7bb45056ad1b9c4bc5880f6d372aea83abf871d929a
generated_at: '2026-11-16T12:48:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: maps text, images, videos, audio and documents into a single, unified
  embedding space
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:01+00:00'
  input_hash: 62c1e906b5e682d1bf0b1a3168c6bc6e6ebe494c729a6a1030b845587dc30031
---

# Gemini Embedding 2: Our First Natively Multimodal Embedding Model

The blog introduces Gemini Embedding 2, a fully multimodal embedding model built on the Gemini architecture, released in Public Preview via the Gemini API and Vertex AI. It maps text (up to 8192 tokens), images (up to 6 PNG/JPEG per request), video (up to 120 seconds MP4/MOV), audio (no transcription needed), and PDFs (up to 6 pages) into a unified embedding space across 100+ languages, supports interleaved inputs, and uses MRL for flexible dimensions (3072/1536/768). The blog claims state-of-the-art performance on text, image, and video tasks and cites early-access partner results.

## Practical use

Provides developers building cross-modal RAG, semantic search, or clustering with concrete modality limits, dimension options, and integrations (LangChain, LlamaIndex, Weaviate, etc.).

## Evidence and limitations

The model was in Public Preview at the time; performance and latency figures (e.g., partner-reported Recall@1) are vendor or early-user self-reported, not independently verified.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2)
