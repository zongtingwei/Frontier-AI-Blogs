---
article_id: e406883ab1442733f548
source_content_hash: bb053d620030c4dc06635d41f13cb6cd757e2ba08afa79d38ce4ac25a51fc88f
source_summary_hash: 8fa730839fd493088ac06348c366d091f154d08e98c9a0067fae142f11f1ec36
generated_at: '2026-12-11T03:20:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Qwen3-VL-Embedding-8B attains an overall score of 77.8 on MMEB-V2,
  ranking first among all models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:15+00:00'
  input_hash: fcbb1e052d7e1b43f5f94c39889ff832d4bead337fada5eae88d5d9bb0c904a5
---

# Qwen3-VL-Embedding and Qwen3-VL-Reranker: A Unified Framework for State-of-the-Art Multimodal Retrieval and Ranking

Tongyi Lab's technical report describes multimodal retrieval models built on Qwen3-VL: a bi-encoder embedding model mapping text, images, visual documents, and video into a unified representation space, and a cross-encoder reranker for fine-grained query-document relevance. About 300 million synthetic training samples were generated with Qwen3-VL-32B across classification, QA, retrieval, video tasks, and moment retrieval, with positive-sample refinement and hard negative mining, followed by three-stage training: large-scale contrastive pretraining, multi-task contrastive learning plus supervised fine-tuning (training the reranker in parallel), and reranker distillation with model merging. The models support Matryoshka Representation Learning for flexible vector dimensions, int8 quantization-aware training, up to 32K token input, 30+ languages, and 2B/8B sizes; Qwen3-VL-Embedding-8B scored 77.8 on MMEB-V2 (as of January 2026 evaluation) and 67.9 on MMTEB, the Reranker-8B improved over the 2B by about 4.1 points, and ablations show reducing 1024 to 512 dimensions cuts text retrieval by only ~1.4% with int8 quantization nearly lossless but binary quantization clearly lossy.

## Practical use

Offers a complete recipe for multimodal embedding/reranker data synthesis, hard negative mining, multi-stage training, and distillation/merging, plus practical accuracy-storage-latency tradeoffs of MRL and quantization-aware training for unified image-text-video retrieval systems.

## Evidence and limitations

Scores are self-reported (MMEB-V2 lead dated January 2026); text-only performance slightly trails same-scale Qwen3 Embedding models, binary quantization and low dimensions degrade noticeably, gains from larger visual resources show diminishing returns with slight regressions on very long contexts, and synthetic data quality depends on Qwen3-VL-32B annotations.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3-VL-Embedding/main/assets/qwen3vlembedding_technical_report.pdf)
