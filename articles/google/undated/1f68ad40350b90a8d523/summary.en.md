---
article_id: 1f68ad40350b90a8d523
source_content_hash: 0518f5bbd4e5a331baa0a61514453d9413114646fce1011cb14a3712d32eb0ea
source_summary_hash: 22b67fd8e0338c4db06af55f4a5e81ae8f8d1d854f05f34ac7ddc085348fbcb0
generated_at: '2026-11-16T15:52:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: EmbeddingGemma is a 300M parameter, state-of-the-art for its size,
  open embedding model from Google
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: ed03314b606485bb036fdda383d430ceeac5014fa7020146e3cdd9dbd91414b4
---

# EmbeddingGemma Model Card

EmbeddingGemma is a 300M-parameter open embedding model from Google, initialized from T5Gemma (Gemma 3), with up to 2K input context and 768-dim outputs that can be truncated to 512, 256, or 128 dims via Matryoshka Representation Learning and re-normalized. It was trained on roughly 320 billion tokens of web documents, code, and technical documentation across 100+ languages plus synthetic data for retrieval, classification, and sentiment tasks, with CSAM filtering, sensitive personal information filtering, and quality/safety screening. Evaluations show the full-precision checkpoint scoring 61.15 on MTEB Multilingual v2 (768d), 69.67 on English v2, and 68.76 on Code v1, with quantized QAT versions (Q8_0, Q4_0, mixed precision) showing only minor degradation, e.g. 60.93 for Multilingual v2 Q8_0. The card also provides recommended prompt formats for retrieval, QA, fact-checking, classification, clustering, semantic similarity, and code retrieval.

## Practical use

Useful for developers deploying embedding models locally on resource-constrained devices like phones and laptops: the card's prompt templates can be applied directly to retrieval, classification, or clustering tasks, and the quantization evaluation table helps choose between Q4_0 and Q8_0 checkpoints to balance size and accuracy.

## Evidence and limitations

All figures are self-reported in the official model card and based on specific MTEB dataset versions, so real-world task performance may differ. The card notes that training data bias and coverage affect capability, the model may struggle with nuanced semantics, sarcasm, or figurative language, and semantic similarity use is not suitable for retrieval scenarios.

[Source](https://ai.google.dev/gemma/docs/embeddinggemma/model_card)
