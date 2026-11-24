# EmbeddingGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/73108ff850bc8c003c6774718d76360e73e3e25f205e4b0e30ae6cab4e69a5e5.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 September 2025

Google DeepMind's EmbeddingGemma is a 300M-parameter open text embedding model built on Gemma 3 (T5Gemma initialization), aimed at search and retrieval tasks such as classification, clustering, and semantic similarity search. It accepts text with a 2K max context and outputs 768-dimensional vectors that can be truncated to 512, 256, or 128 dimensions via Matryoshka Representation Learning (MRL) with renormalization. Trained on roughly 320 billion tokens across 100+ languages (web documents, code, technical documentation, plus synthetic data for retrieval, classification, and sentiment tasks, filtered for CSAM, sensitive data, quality, and safety) on TPUv5e hardware using JAX and ML Pathways, it scores on MTEB Multilingual v2 / English v2 / Code v1: full-precision 768d Mean (Task) of 61.15, 69.67, and 68.76 respectively, dropping to 58.23 multilingual at 128d; QAT quantized checkpoints (e.g., Q4_0 768d at 60.62 multilingual) show limited degradation. The model supports use-case-specific prompt prefixes (e.g., task: search result | query:) to optimize query or document embeddings.

## Practical use

Useful for deploying lightweight embedding models on mobile or resource-constrained environments; the report helps choose accuracy-efficiency tradeoffs between embedding dimensions and quantization, and offers official prompt templates for optimizing retrieval, QA, and classification tasks.

## Evidence and limitations

The model card notes that training data bias and coverage limits model capability, which may struggle with subtle semantics, sarcasm, or figurative language. MTEB scores are official benchmark results, not real-world business outcomes; provided document prompts with titles must be manually formatted and may or may not improve performance.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card)
