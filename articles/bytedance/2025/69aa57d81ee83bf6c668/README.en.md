# Training Methods and Leaderboard Results for the Seed1.5-Embedding Retrieval Model

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-12

The ByteDance Seed team describes an MoE two-tower embedding model based on Seed1.5, using bidirectional attention, two-stage contrastive learning, iterative hard-negative mining, false-negative filtering, and separately constructed general and reasoning-intensive retrieval data. MRL supports vectors from 256 to 2,048 dimensions, while the document tower uses no prompts so document vectors can be reused. The team reports then-state-of-the-art results on MTEB, CMTEB, and BRIGHT, with ablations showing that pre-finetuning, negative handling, and synthetic data improve different retrieval tasks.

## Practical use

The article provides a concrete reference for training retrieval or RAG embedding models, including loss functions, negative handling, reasoning-retrieval data construction, and trade-offs between vector dimensions and storage overhead.

## Evidence and limitations

The leaderboard and ablation results are reported by the team, and some detailed metrics appear only in images. Synthetic data was not used for Chinese retrieval, and leaderboard gains do not directly establish real-world search improvements; Volcano Ark API availability was a statement about that time.

[Source](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
