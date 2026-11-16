# Qwen3 Embedding Series: Open Text Embedding and Reranking Models

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-05

The blog releases the Qwen3 Embedding series, built on the Qwen3 foundation, with 0.6B/4B/8B embedding models (32K sequence length, MRL custom dimensions, instruction-aware) and three reranker sizes, open-sourced under Apache 2.0 on Hugging Face and ModelScope. Embedding models use a dual-encoder architecture (final [EOS] hidden state), rerankers use cross-encoders. Training follows three stages: weakly supervised contrastive pre-training, supervised training on labeled data, and model merging; official results report the 8B embedding model ranking No.1 on the MTEB multilingual leaderboard (June 5, 2025, score 70.58).

## Practical use

Suitable for building multilingual retrieval and reranking pipelines: sizes from 0.6B to 8B allow efficiency-effectiveness tradeoffs, with instruction-awareness and MRL for task customization; the training framework (multi-stage plus synthesized weakly supervised data) is a reference for embedding model training.

## Evidence and limitations

Rankings and scores are officially self-reported, with reranker scores based on top-100 candidates retrieved by Qwen3-Embedding-0.6B; real deployment results vary by scenario and require independent validation.

[Source](https://qwenlm.github.io/blog/qwen3-embedding)
