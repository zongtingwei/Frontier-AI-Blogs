---
article_id: 69aa57d81ee83bf6c668
source_content_hash: 916899e6348b794f27ea929eef27f6c782b1f9102b18dc182d9d36eac2246b31
source_summary_hash: 09328d34ceedbfe50f73efa8a4a97aa74bb1fcd7ae0db57887b054299d70e068
generated_at: '2026-11-16T13:19:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Seed1.5-Embedding has achieved state-of-the-art (SOTA) performance
  in both Chinese and English tasks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:19:39+00:00'
  input_hash: 2efbfafdfcada8ed1748b7c3bff16fec489b2921b1356a857bc312c815d96b28
---

# ByteDance Seed1.5-Embedding: Training for General and Reasoning Retrieval

The ByteDance Seed team describes Seed1.5-Embedding’s two-stage contrastive-learning pipeline, reasoning-intensive retrieval data, MoE architecture, and Matryoshka Representation Learning, together with hard-negative mining, false-negative filtering, and synthetic data. The blog reports SOTA results on Chinese and English MTEB tasks and on the English BRIGHT reasoning-intensive retrieval leaderboard; its API was available on Volcano Ark at the time.

## Practical use

It can support vector retrieval systems for search, RAG, recommendation, classification, and clustering. MRL provides 256-, 512-, 1024-, and 2048-dimensional representations for trading off quality and storage.

## Evidence and limitations

SOTA, margin, and efficiency claims are the team’s reported results on MTEB and English BRIGHT; BRIGHT is not a Chinese leaderboard, and the blog does not provide a complete independently reproducible evaluation setup.

[Source](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
