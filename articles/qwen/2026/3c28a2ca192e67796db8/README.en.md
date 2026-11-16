# Qwen3-VL-Embedding and Qwen3-VL-Reranker: For the Next Generation of Multimodal Retrieval

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-08

The Qwen team released Qwen3-VL-Embedding and Qwen3-VL-Reranker, built on the Qwen3-VL foundation model, in 2B and 8B sizes, uniformly handling text, image, screenshot, and video inputs. The embedding model uses a dual-tower architecture with the [EOS] token hidden state as the semantic vector; the reranker uses a single-tower cross-encoder that predicts yes/no token probabilities to produce relevance scores. Officially reported results: the 8B embedding model surpasses prior open-source and commercial models on MMEB-v2, the 8B reranker performs best on most retrieval tasks, and on text-only multilingual MMTEB it trails the same-size text-only Qwen3-Embedding but remains competitive with other models of similar size.

## Practical use

Explains the architecture of two-stage multimodal retrieval (embedding recall plus reranker refinement) and benchmark results, and provides model specs (32K sequence length, quantization and MRL support, instruction awareness, 30+ languages) plus Python usage examples, useful for developers selecting and integrating models for image-text, video, and visual document retrieval.

## Evidence and limitations

Evaluation results are officially self-reported, based mainly on MMEB-v2, MMTEB, JinaVDR, and ViDoRe v3 benchmarks; the model is weaker than same-size text-only models on text-only multilingual retrieval. Deployment performance, license details, and production readiness should be verified in the model repository.

[Source](https://qwen.ai/blog?id=qwen3-vl-embedding)
