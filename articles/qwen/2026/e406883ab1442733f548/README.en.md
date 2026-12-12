# Qwen3-VL-Embedding and Qwen3-VL-Reranker: A Unified Framework for State-of-the-Art Multimodal Retrieval and Ranking

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/6e3ae8b1302fb31618c2db19d89791fced1c55c85cb0871eb01f0d8081b56c0e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-08

Tongyi Lab's technical report describes multimodal retrieval models built on Qwen3-VL: a bi-encoder embedding model mapping text, images, visual documents, and video into a unified representation space, and a cross-encoder reranker for fine-grained query-document relevance. About 300 million synthetic training samples were generated with Qwen3-VL-32B across classification, QA, retrieval, video tasks, and moment retrieval, with positive-sample refinement and hard negative mining, followed by three-stage training: large-scale contrastive pretraining, multi-task contrastive learning plus supervised fine-tuning (training the reranker in parallel), and reranker distillation with model merging. The models support Matryoshka Representation Learning for flexible vector dimensions, int8 quantization-aware training, up to 32K token input, 30+ languages, and 2B/8B sizes; Qwen3-VL-Embedding-8B scored 77.8 on MMEB-V2 (as of January 2026 evaluation) and 67.9 on MMTEB, the Reranker-8B improved over the 2B by about 4.1 points, and ablations show reducing 1024 to 512 dimensions cuts text retrieval by only ~1.4% with int8 quantization nearly lossless but binary quantization clearly lossy.

## Practical use

Offers a complete recipe for multimodal embedding/reranker data synthesis, hard negative mining, multi-stage training, and distillation/merging, plus practical accuracy-storage-latency tradeoffs of MRL and quantization-aware training for unified image-text-video retrieval systems.

## Evidence and limitations

Scores are self-reported (MMEB-V2 lead dated January 2026); text-only performance slightly trails same-scale Qwen3 Embedding models, binary quantization and low dimensions degrade noticeably, gains from larger visual resources show diminishing returns with slight regressions on very long contexts, and synthetic data quality depends on Qwen3-VL-32B annotations.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3-VL-Embedding/main/assets/qwen3vlembedding_technical_report.pdf)
