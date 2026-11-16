# Gemini Embedding 2: Our First Natively Multimodal Embedding Model

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-10

The blog introduces Gemini Embedding 2, a fully multimodal embedding model built on the Gemini architecture, released in Public Preview via the Gemini API and Vertex AI. It maps text (up to 8192 tokens), images (up to 6 PNG/JPEG per request), video (up to 120 seconds MP4/MOV), audio (no transcription needed), and PDFs (up to 6 pages) into a unified embedding space across 100+ languages, supports interleaved inputs, and uses MRL for flexible dimensions (3072/1536/768). The blog claims state-of-the-art performance on text, image, and video tasks and cites early-access partner results.

## Practical use

Provides developers building cross-modal RAG, semantic search, or clustering with concrete modality limits, dimension options, and integrations (LangChain, LlamaIndex, Weaviate, etc.).

## Evidence and limitations

The model was in Public Preview at the time; performance and latency figures (e.g., partner-reported Recall@1) are vendor or early-user self-reported, not independently verified.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2)
