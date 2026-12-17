---
article_id: 69aa57d81ee83bf6c668
source_content_hash: b448099c049e415d28d8e1449a6e672ea98fef7ec9835f3ea8f14eaecedeb20b
source_summary_hash: 174f5ef4799f8efccd9b7c51e55e3f209e1e2953b8bd9543635eba22b7f9410f
generated_at: '2026-12-17T05:37:28+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Designed a two-stage contrastive learning training pipeline with meticulously
  constructed training data
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:28+00:00'
  input_hash: e4f621a65768a819a8f1bd1e003d52659b633c5e6133b2c6d05a5b2b6b194c98
---

# Training Methods and Leaderboard Results for the Seed1.5-Embedding Retrieval Model

The ByteDance Seed team describes an MoE two-tower embedding model based on Seed1.5, using bidirectional attention, two-stage contrastive learning, iterative hard-negative mining, false-negative filtering, and separately constructed general and reasoning-intensive retrieval data. MRL supports vectors from 256 to 2,048 dimensions, while the document tower uses no prompts so document vectors can be reused. The team reports then-state-of-the-art results on MTEB, CMTEB, and BRIGHT, with ablations showing that pre-finetuning, negative handling, and synthetic data improve different retrieval tasks.

## Practical use

The article provides a concrete reference for training retrieval or RAG embedding models, including loss functions, negative handling, reasoning-retrieval data construction, and trade-offs between vector dimensions and storage overhead.

## Evidence and limitations

The leaderboard and ablation results are reported by the team, and some detailed metrics appear only in images. Synthetic data was not used for Chinese retrieval, and leaderboard gains do not directly establish real-world search improvements; Volcano Ark API availability was a statement about that time.

[Source](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
