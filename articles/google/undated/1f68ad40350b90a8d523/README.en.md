# EmbeddingGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/4b85eab83a895633b7a9a2c19ccd1ebafa57a7ac88183d8897df79c1c2e4fe00.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 September 2025

EmbeddingGemma is a 300M-parameter open embedding model from Google, initialized from T5Gemma (Gemma 3), with up to 2K input context and 768-dim outputs that can be truncated to 512, 256, or 128 dims via Matryoshka Representation Learning and re-normalized. It was trained on roughly 320 billion tokens of web documents, code, and technical documentation across 100+ languages plus synthetic data for retrieval, classification, and sentiment tasks, with CSAM filtering, sensitive personal information filtering, and quality/safety screening. Evaluations show the full-precision checkpoint scoring 61.15 on MTEB Multilingual v2 (768d), 69.67 on English v2, and 68.76 on Code v1, with quantized QAT versions (Q8_0, Q4_0, mixed precision) showing only minor degradation, e.g. 60.93 for Multilingual v2 Q8_0. The card also provides recommended prompt formats for retrieval, QA, fact-checking, classification, clustering, semantic similarity, and code retrieval.

## Practical use

Useful for developers deploying embedding models locally on resource-constrained devices like phones and laptops: the card's prompt templates can be applied directly to retrieval, classification, or clustering tasks, and the quantization evaluation table helps choose between Q4_0 and Q8_0 checkpoints to balance size and accuracy.

## Evidence and limitations

All figures are self-reported in the official model card and based on specific MTEB dataset versions, so real-world task performance may differ. The card notes that training data bias and coverage affect capability, the model may struggle with nuanced semantics, sarcasm, or figurative language, and semantic similarity use is not suitable for retrieval scenarios.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card)
