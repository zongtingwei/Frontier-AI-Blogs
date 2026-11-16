# ByteDance Seed1.5-Embedding: Training for General and Reasoning Retrieval

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-12

The ByteDance Seed team describes Seed1.5-Embedding’s two-stage contrastive-learning pipeline, reasoning-intensive retrieval data, MoE architecture, and Matryoshka Representation Learning, together with hard-negative mining, false-negative filtering, and synthetic data. The blog reports SOTA results on Chinese and English MTEB tasks and on the English BRIGHT reasoning-intensive retrieval leaderboard; its API was available on Volcano Ark at the time.

## Practical use

It can support vector retrieval systems for search, RAG, recommendation, classification, and clustering. MRL provides 256-, 512-, 1024-, and 2048-dimensional representations for trading off quality and storage.

## Evidence and limitations

SOTA, margin, and efficiency claims are the team’s reported results on MTEB and English BRIGHT; BRIGHT is not a Chinese leaderboard, and the blog does not provide a complete independently reproducible evaluation setup.

[Source](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
