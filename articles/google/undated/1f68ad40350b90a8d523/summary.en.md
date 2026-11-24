---
article_id: 1f68ad40350b90a8d523
source_content_hash: 85fb4258ab5ffe839670492e9e2570dadecf3de2589ac50440e334d27945f848
source_summary_hash: 428998c5d4694f1f6608410582af28d3eed312d43f63c089a4d858827abdf43d
generated_at: '2026-11-24T06:27:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: EmbeddingGemma is a 300M parameter, state-of-the-art for its size,
  open embedding model from Google
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:07+00:00'
  input_hash: 9bd55606cfd3aee2c03b2b94273f5f64f5e52ba0ea39725cd5e05de3e88fe0ee
---

# EmbeddingGemma Model Card

Google DeepMind's EmbeddingGemma is a 300M-parameter open text embedding model built on Gemma 3 (T5Gemma initialization), aimed at search and retrieval tasks such as classification, clustering, and semantic similarity search. It accepts text with a 2K max context and outputs 768-dimensional vectors that can be truncated to 512, 256, or 128 dimensions via Matryoshka Representation Learning (MRL) with renormalization. Trained on roughly 320 billion tokens across 100+ languages (web documents, code, technical documentation, plus synthetic data for retrieval, classification, and sentiment tasks, filtered for CSAM, sensitive data, quality, and safety) on TPUv5e hardware using JAX and ML Pathways, it scores on MTEB Multilingual v2 / English v2 / Code v1: full-precision 768d Mean (Task) of 61.15, 69.67, and 68.76 respectively, dropping to 58.23 multilingual at 128d; QAT quantized checkpoints (e.g., Q4_0 768d at 60.62 multilingual) show limited degradation. The model supports use-case-specific prompt prefixes (e.g., task: search result | query:) to optimize query or document embeddings.

## Practical use

Useful for deploying lightweight embedding models on mobile or resource-constrained environments; the report helps choose accuracy-efficiency tradeoffs between embedding dimensions and quantization, and offers official prompt templates for optimizing retrieval, QA, and classification tasks.

## Evidence and limitations

The model card notes that training data bias and coverage limits model capability, which may struggle with subtle semantics, sarcasm, or figurative language. MTEB scores are official benchmark results, not real-world business outcomes; provided document prompts with titles must be manually formatted and may or may not improve performance.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card)
