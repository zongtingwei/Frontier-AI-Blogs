---
article_id: e1a4961f4943820d0267
source_content_hash: 7c59c2c0b9ccf5cf26917bfd2410f376ececd9cf33867e3cf0e2aefb81bfb0cd
source_summary_hash: 3c18dff09f03ad212db42d15de62e4e29c4d1477779dd7e54fed77149aafa8ae
generated_at: '2026-11-16T08:45:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a powerful embedding model built on Seed1.6-Flash
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:50+00:00'
  input_hash: 74ac1be00485548e573f9ce12fbc0f461802201e4f4e828c5642697cdf9ad8eb
---

# Built on Seed1.6-Flash, Seed-1.6-Embedding Launched

ByteDance's Seed team released Seed-1.6-Embedding, an embedding model built on Seed1.6-Flash that uses a dual-tower structure and extracts embeddings from the last hidden-layer vector of the [EOS] token. Training has three stages: text-only contrastive learning, multimodal alignment on tens of millions of image-text and video-text pairs, and multi-task fine-tuning. Officially reported results include 75.62 on the CMTEB Chinese benchmark, 77.78 on MMEB_v2 Image (leading second place by 5.6 points), a 20.1-point lead on Video, and support for mixed text, image, and video retrieval with [2048, 1024] dimension settings.

## Practical use

Useful for understanding the three-stage training pipeline and data construction for building multimodal embedding models on a VLM, and as a reference for selecting embedding models for retrieval, classification, and semantic matching tasks. The API was available at the time via Volcano Engine (Model ID: doubao-embedding-vision-250615).

## Evidence and limitations

Performance figures are officially self-reported benchmark scores as of 2025-06-28, with no third-party replication. Dataset details and negative-sample mining strategies are described only at a high level, with no full ablation studies provided.

[Source](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)
