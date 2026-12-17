# Seed-1.6-Embedding Multimodal Embedding Model Launch

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-28

The blog introduces Seed-1.6-Embedding, a dual-tower embedding model built on Seed1.6-Flash. It uses the final hidden vector of the [EOS] token to represent text, images, and videos, supports 2048/1024 dimensions, and enables cross-modal hybrid retrieval. Training proceeds through text-only contrastive learning, alignment on tens of millions of image-text and video-text pairs, and task-oriented instruction fine-tuning. Official results through June 28 report 75.62 on CMTEB and 77.78 on MMEB-V2 Image, with leads of 5.6 and 20.1 points over second place on the image and video leaderboards, respectively.

## Practical use

It provides a reference for dual-tower design, three-stage training, hard-negative mining, and dimension reduction in multimodal retrieval models, as well as historical leaderboard evidence for model selection in retrieval, classification, and semantic matching.

## Evidence and limitations

The performance figures are official self-reported results through June 28; the text does not reproduce the full image tables or provide independent replication. Degradation at lower dimensions is described only as minimal. The Volcengine API and model ID are historical information and do not establish current availability.

[Source](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)
