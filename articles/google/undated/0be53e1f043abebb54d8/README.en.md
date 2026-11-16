# EmbeddingGemma 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/f747a96a583b0ce2776edf421718d07b38fc73cfdd234639de5bb3682c22a808.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 6 October 2026

The model card documents Google DeepMind's open multimodal embedding model EmbeddingGemma 2, with 740M total parameters: a 270M text backbone (130M transformer + 140M embedder), a 170M vision encoder, and a 300M audio encoder. It maps text (including code), images, video, and audio into a shared 768-dimensional vector space, supports 100+ languages and 8192-token context, and natively supports Matryoshka representation learning allowing truncation to 512d, 256d, or 128d. Reported benchmarks at full 768d include MTEB Multilingual v2 61.36, MTEB Code v1 78.68 (up ~14% from 68.76 for the previous generation), MIEB Lite 65.67, MMEB v2 video Hit@1 50.67, and MSEB retrieval MRR@10 69.54; truncation to 256d loses little quality, while 128d clearly degrades multimodal quality (MMEB v2 drops from 59.01 to 45.65). The card also covers task instruction prefixes for two usage patterns (asymmetric retrieval and symmetric classification), on-demand encoder loading (text-only needs only the 270M backbone), multimodal interleaved input (280 tokens/image, 140 tokens/video frame, 25 tokens/second of audio by default), and precision guidance (bfloat16 or float32 required; float16 causes NaNs or silent degradation). It is a pretrained embedding model without post-training safety alignment; safety relies on data filtering, and downstream application-layer safeguards are the deployer's responsibility.

## Practical use

Useful for deploying multimodal semantic search, RAG, classification, clustering, and similarity on consumer devices; the truncation benchmark table helps select vector dimensions within storage budgets, and the on-demand encoder loading and precision guidance can directly reduce deployment memory and error risk.

## Evidence and limitations

Benchmark results come from full-precision checkpoints on official benchmarks, and real-world workload quality may differ; 128d truncation degrades multimodal tasks noticeably and the report recommends validating on your own data. Language performance is uneven, omitting task prefixes reduces embedding quality, and the model performs no output-level moderation, so application-layer safety and fairness testing falls to the deployer.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2)
