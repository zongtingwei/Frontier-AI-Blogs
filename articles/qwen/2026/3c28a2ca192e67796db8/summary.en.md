---
article_id: 3c28a2ca192e67796db8
source_content_hash: d3734e0c60c059efb7dfbbafca99a5c803a6e47da0f2595189af5106b17387d2
source_summary_hash: c28b751056b19cebd67eb391756a2fdb38043a6094a644086ce437f9253b9e93
generated_at: '2026-11-16T08:45:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The reranker takes a (query, document) pair as input
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:42+00:00'
  input_hash: a199a6e0a29c0cde80d8c2f997bd6f83200895b0b9828f4d138c28970821314a
---

# Qwen3-VL-Embedding and Qwen3-VL-Reranker: For the Next Generation of Multimodal Retrieval

The Qwen team released Qwen3-VL-Embedding and Qwen3-VL-Reranker, built on the Qwen3-VL foundation model, in 2B and 8B sizes, uniformly handling text, image, screenshot, and video inputs. The embedding model uses a dual-tower architecture with the [EOS] token hidden state as the semantic vector; the reranker uses a single-tower cross-encoder that predicts yes/no token probabilities to produce relevance scores. Officially reported results: the 8B embedding model surpasses prior open-source and commercial models on MMEB-v2, the 8B reranker performs best on most retrieval tasks, and on text-only multilingual MMTEB it trails the same-size text-only Qwen3-Embedding but remains competitive with other models of similar size.

## Practical use

Explains the architecture of two-stage multimodal retrieval (embedding recall plus reranker refinement) and benchmark results, and provides model specs (32K sequence length, quantization and MRL support, instruction awareness, 30+ languages) plus Python usage examples, useful for developers selecting and integrating models for image-text, video, and visual document retrieval.

## Evidence and limitations

Evaluation results are officially self-reported, based mainly on MMEB-v2, MMTEB, JinaVDR, and ViDoRe v3 benchmarks; the model is weaker than same-size text-only models on text-only multilingual retrieval. Deployment performance, license details, and production readiness should be verified in the model repository.

[Source](https://qwen.ai/blog?id=qwen3-vl-embedding)
