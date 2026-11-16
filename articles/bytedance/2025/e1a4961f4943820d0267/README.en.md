# Built on Seed1.6-Flash, Seed-1.6-Embedding Launched

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-28

ByteDance's Seed team released Seed-1.6-Embedding, an embedding model built on Seed1.6-Flash that uses a dual-tower structure and extracts embeddings from the last hidden-layer vector of the [EOS] token. Training has three stages: text-only contrastive learning, multimodal alignment on tens of millions of image-text and video-text pairs, and multi-task fine-tuning. Officially reported results include 75.62 on the CMTEB Chinese benchmark, 77.78 on MMEB_v2 Image (leading second place by 5.6 points), a 20.1-point lead on Video, and support for mixed text, image, and video retrieval with [2048, 1024] dimension settings.

## Practical use

Useful for understanding the three-stage training pipeline and data construction for building multimodal embedding models on a VLM, and as a reference for selecting embedding models for retrieval, classification, and semantic matching tasks. The API was available at the time via Volcano Engine (Model ID: doubao-embedding-vision-250615).

## Evidence and limitations

Performance figures are officially self-reported benchmark scores as of 2025-06-28, with no third-party replication. Dataset details and negative-sample mining strategies are described only at a high level, with no full ablation studies provided.

[Source](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)
