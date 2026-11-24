---
article_id: 0be53e1f043abebb54d8
source_content_hash: 68c04a869ce5769e6b098fc05645e5fabfb63bceea1ec4a8f408b6b0adae163e
source_summary_hash: 18d7837b0aeb232a54112904e6c12ad0097def173a3875fce0f2bf3979c154f7
generated_at: '2026-11-24T06:39:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: maps text (incl. code), images, video, and audio inputs---and combinations
  thereof---into a single, unified 768-dimensional vector space
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:40:02+00:00'
  input_hash: 00615883998daa62db8d295de5eae524a8bb58d871c9d8fd6fdcbec71fb0433c
---

# EmbeddingGemma 2 Model Card

EmbeddingGemma 2 is an open-source multilingual multimodal embedding model from Google DeepMind that maps text (including code), images, video, and audio into a unified 768-dimensional vector space. It has 740M total parameters—a 130M transformer backbone, 140M embedder, and optionally loaded vision (170M) and audio (300M) encoders—built on Gemma 4, supporting 100+ languages and an 8192-token context window. It uses Matryoshka Representation Learning so outputs can be truncated to 512/256/128 dimensions; truncation to 256d is nearly lossless (MTEB multilingual drops from 61.36 to 60.41) while 128d notably hurts multimodal quality (MMEB v2 falls from 59.01 to 45.65), with vector storage reducible up to 6x. Benchmarks include code-task NDCG@10 of 78.68 (~14% improvement over the predecessor), MIEB lite 65.67, MMEB v2 video retrieval Hit@1 50.67, and MSEB retrieval MRR@10 69.54. Best practices: task-specific instruction prefixes for text (asymmetric retrieval vs. symmetric classification), multimodal inputs via placeholders like `<|image|>` in shared context (280 tokens/image, 140 tokens/video frame, 25 tokens/second of audio), and bfloat16 or float32 inference only (float16 causes NaNs or silent degradation). Pretraining data cuts off January 2025, covers 140+ languages, and was filtered for CSAM and sensitive data; the model is a pretrained embedding model with no post-training safety alignment, so deployment-layer safety is the deployer's responsibility.

## Practical use

Useful for deploying small multimodal embedding models on consumer devices: selectively load encoders per modality (text-only is 270M), truncate via MRL to cut storage costs, choose instruction prefixes per task, and avoid the float16 precision pitfall; the truncation-dimension comparison table directly informs storage-quality tradeoff decisions for vector databases.

## Evidence and limitations

All benchmark results are Google-reported full-precision checkpoint scores with no third-party reproduction, and the per-modality benchmarks (MIEB, MMEB v2, MSEB, MAEB) have no comparable baselines from the predecessor; 128d truncation significantly degrades multimodal quality, so Google recommends validating on your own workloads first. Performance varies by language, data bias, and task complexity; safety filtering applies only to pretraining data, and downstream risks of the embeddings must be assessed by developers.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2)
