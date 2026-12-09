# EmbeddingGemma 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/37964b86d3e4ba04effde6ef1372bf548af5692e777abbbd8dc85a74bb3cb800.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 6 October 2026

EmbeddingGemma 2 is an open-source multilingual multimodal embedding model from Google DeepMind that maps text (including code), images, video, and audio into a unified 768-dimensional vector space. It has 740M total parameters—a 130M transformer backbone, 140M embedder, and optionally loaded vision (170M) and audio (300M) encoders—built on Gemma 4, supporting 100+ languages and an 8192-token context window. It uses Matryoshka Representation Learning so outputs can be truncated to 512/256/128 dimensions; truncation to 256d is nearly lossless (MTEB multilingual drops from 61.36 to 60.41) while 128d notably hurts multimodal quality (MMEB v2 falls from 59.01 to 45.65), with vector storage reducible up to 6x. Benchmarks include code-task NDCG@10 of 78.68 (~14% improvement over the predecessor), MIEB lite 65.67, MMEB v2 video retrieval Hit@1 50.67, and MSEB retrieval MRR@10 69.54. Best practices: task-specific instruction prefixes for text (asymmetric retrieval vs. symmetric classification), multimodal inputs via placeholders like `<|image|>` in shared context (280 tokens/image, 140 tokens/video frame, 25 tokens/second of audio), and bfloat16 or float32 inference only (float16 causes NaNs or silent degradation). Pretraining data cuts off January 2025, covers 140+ languages, and was filtered for CSAM and sensitive data; the model is a pretrained embedding model with no post-training safety alignment, so deployment-layer safety is the deployer's responsibility.

## Practical use

Useful for deploying small multimodal embedding models on consumer devices: selectively load encoders per modality (text-only is 270M), truncate via MRL to cut storage costs, choose instruction prefixes per task, and avoid the float16 precision pitfall; the truncation-dimension comparison table directly informs storage-quality tradeoff decisions for vector databases.

## Evidence and limitations

All benchmark results are Google-reported full-precision checkpoint scores with no third-party reproduction, and the per-modality benchmarks (MIEB, MMEB v2, MSEB, MAEB) have no comparable baselines from the predecessor; 128d truncation significantly degrades multimodal quality, so Google recommends validating on your own workloads first. Performance varies by language, data bias, and task complexity; safety filtering applies only to pretraining data, and downstream risks of the embeddings must be assessed by developers.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2)
