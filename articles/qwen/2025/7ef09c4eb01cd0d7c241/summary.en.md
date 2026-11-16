---
article_id: 7ef09c4eb01cd0d7c241
source_content_hash: ea5138dcf6dd5fab558d18e463d990d5b7a9380e364af39b6273170474f3a49b
source_summary_hash: 32e858a6864a385c617737af715a588fab1a624dc0fdb17b517337890419eede
generated_at: '2026-11-16T12:47:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new proprietary model of the Qwen model family. These models are
  specifically designed for
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:15+00:00'
  input_hash: 62ae877823c093af5169e40b50fc3aef43bcae20a129849ec2ac60ddb0c6b933
---

# Qwen3 Embedding Series: Open Text Embedding and Reranking Models

The blog releases the Qwen3 Embedding series, built on the Qwen3 foundation, with 0.6B/4B/8B embedding models (32K sequence length, MRL custom dimensions, instruction-aware) and three reranker sizes, open-sourced under Apache 2.0 on Hugging Face and ModelScope. Embedding models use a dual-encoder architecture (final [EOS] hidden state), rerankers use cross-encoders. Training follows three stages: weakly supervised contrastive pre-training, supervised training on labeled data, and model merging; official results report the 8B embedding model ranking No.1 on the MTEB multilingual leaderboard (June 5, 2025, score 70.58).

## Practical use

Suitable for building multilingual retrieval and reranking pipelines: sizes from 0.6B to 8B allow efficiency-effectiveness tradeoffs, with instruction-awareness and MRL for task customization; the training framework (multi-stage plus synthesized weakly supervised data) is a reference for embedding model training.

## Evidence and limitations

Rankings and scores are officially self-reported, with reranker scores based on top-100 candidates retrieved by Qwen3-Embedding-0.6B; real deployment results vary by scenario and require independent validation.

[Source](https://qwenlm.github.io/blog/qwen3-embedding)
