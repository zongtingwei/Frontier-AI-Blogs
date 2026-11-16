# Qwen3.8-Flash-Next: A New Architecture, Towards Ultimate Cost-Efficiency

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-26

The blog introduces the open-weight multimodal MoE model Qwen3.8-Flash-Next, a preview of the Qwen4 architecture that combines GDN with micro-block sparse attention (QSA), four-branch gated residuals, N-gram embeddings, and the Muon optimizer. The main backbone has 125B parameters plus 51B embedding parameters, with 6B parameters activated per token. Officially reported training cost is about one-ninth of Qwen3.7-Plus, with better coding and office benchmark results; native context is 262,144 tokens, extendable to one million tokens via YaRN.

## Practical use

Useful for research on compressing long-context attention and indexing overhead, embedding table offloading, and optimizer parameter specialization; the included evaluations and API integration examples can inform model selection and reproduction for coding assistants and office agents.

## Evidence and limitations

Performance and cost figures are officially reported, with some benchmarks using internal tests, revised questions, or different harnesses, so they cannot be equated to real business gains. The 8.6x prefill throughput at one million tokens depends on a 90% prefix cache hit rate, and attention kernel speedups do not imply end-to-end speedups; the 51B embedding parameters are excluded from the per-token matrix-multiply budget but still require storage.

[Source](https://qwen.ai/blog?id=qwen3.8-flash-next)
