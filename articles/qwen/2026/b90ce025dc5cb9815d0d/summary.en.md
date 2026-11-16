---
article_id: b90ce025dc5cb9815d0d
source_content_hash: da9f0ce01e899d0996b908fa17e68ef3a76c17a724b69334aee9c747de3a041b
source_summary_hash: 9ebb0e4fadb35a6b24de2e8a9d902d69c2ae21221e8cc5780af61cc6d01e0157
generated_at: '2026-11-16T07:19:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: QSA compresses the sequence into micro-blocks within each layer, reducing
  both the attention cost
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:25+00:00'
  input_hash: dbaea7ee46b52c9a1025d57aab3962e296c0a98c0fa260e08e6e55817e08ea03
---

# Qwen3.8-Flash-Next: A New Architecture, Towards Ultimate Cost-Efficiency

The blog introduces the open-weight multimodal MoE model Qwen3.8-Flash-Next, a preview of the Qwen4 architecture that combines GDN with micro-block sparse attention (QSA), four-branch gated residuals, N-gram embeddings, and the Muon optimizer. The main backbone has 125B parameters plus 51B embedding parameters, with 6B parameters activated per token. Officially reported training cost is about one-ninth of Qwen3.7-Plus, with better coding and office benchmark results; native context is 262,144 tokens, extendable to one million tokens via YaRN.

## Practical use

Useful for research on compressing long-context attention and indexing overhead, embedding table offloading, and optimizer parameter specialization; the included evaluations and API integration examples can inform model selection and reproduction for coding assistants and office agents.

## Evidence and limitations

Performance and cost figures are officially reported, with some benchmarks using internal tests, revised questions, or different harnesses, so they cannot be equated to real business gains. The 8.6x prefill throughput at one million tokens depends on a 90% prefix cache hit rate, and attention kernel speedups do not imply end-to-end speedups; the 51B embedding parameters are excluded from the per-token matrix-multiply budget but still require storage.

[Source](https://qwen.ai/blog?id=qwen3.8-flash-next)
