---
article_id: 00c7711a511fc899767e
source_content_hash: 793f5f0427f37923bd48783ab2e76e1e539ff689227b82f710c2ae9134ba9c1d
source_summary_hash: aa1b8f076c1cbdf840213b5655660bc2b055f4857a146258745fb2300525fbb8
generated_at: '2026-11-16T13:05:20+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: UltraMem effectively addresses high inference costs and memory access
  issues during MoE inference
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:20+00:00'
  input_hash: ebe16597b91e89646a95a61f6d0dbd374f7744fa2528cdc5e9f65bb3278c9acf
---

# UltraMem Ultra-Sparse Architecture Reduces MoE Inference Cost

The ByteDance Doubao team introduces UltraMem, an ultra-sparse model that extends the PKM sparse-memory design through architectural changes, improved value retrieval, and implicit parameter expansion. The blog reports 2×–6× faster inference and up to 83% lower inference cost than MoE under matched parameter and activation conditions, with better performance at some model scales; the paper was accepted by ICLR 2025.

## Practical use

It provides an architectural reference for latency-sensitive inference, code completion, and scalable sparse models, particularly multi-layer memory, TDQKR retrieval, and Implicit Value Expansion.

## Evidence and limitations

The results come from the experiments and comparison settings described in the blog and cannot be directly generalized to every batch size, hardware platform, or task. The post also identifies open issues in sparse-parameter optimization and activation strategies, especially at extremely large batch sizes.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)
