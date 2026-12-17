---
article_id: e1a4961f4943820d0267
source_content_hash: ae6fe940f3fae943d754cc0980a866ff5beee0c58c6a103a5fc36ebe5d339e99
source_summary_hash: 8e54822757f7c246c8134f47f53100da5916087b54410739227fe415c58cae6a
generated_at: '2026-12-16T12:53:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The model architecture is based on Seed1.6-Flash, which fully preserves
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:52+00:00'
  input_hash: 14d566895676e4f042b90b4f2a73f805a709831879f34a708a91438879cf0372
---

# Seed-1.6-Embedding Multimodal Embedding Model Launch

The blog introduces Seed-1.6-Embedding, a dual-tower embedding model built on Seed1.6-Flash. It uses the final hidden vector of the [EOS] token to represent text, images, and videos, supports 2048/1024 dimensions, and enables cross-modal hybrid retrieval. Training proceeds through text-only contrastive learning, alignment on tens of millions of image-text and video-text pairs, and task-oriented instruction fine-tuning. Official results through June 28 report 75.62 on CMTEB and 77.78 on MMEB-V2 Image, with leads of 5.6 and 20.1 points over second place on the image and video leaderboards, respectively.

## Practical use

It provides a reference for dual-tower design, three-stage training, hard-negative mining, and dimension reduction in multimodal retrieval models, as well as historical leaderboard evidence for model selection in retrieval, classification, and semantic matching.

## Evidence and limitations

The performance figures are official self-reported results through June 28; the text does not reproduce the full image tables or provide independent replication. Degradation at lower dimensions is described only as minimal. The Volcengine API and model ID are historical information and do not establish current availability.

[Source](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)
