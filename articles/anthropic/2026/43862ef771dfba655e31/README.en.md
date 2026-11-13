# Progress on provable inference for large language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

The article presents FlashProve, a research prototype that uses zkSNARKs to verify that outputs come from a pre-committed model while hiding the model weights, with code, protocols, and Lean formal proofs released. On 4-bit quantized Llama 4 Maverick, official reports state proof throughput of about 110 tokens per second on a single H100 and roughly 19 MB of proof per 1,024-token request. The scheme proves after the fact, with GPU time overhead about 70 to 95 times the paper's vLLM baseline.

## Practical use

Provides an open-source, researchable approach for model identity verification, inference traffic auditing, and third-party service integrity, and illustrates the boundary between formal protocols and high-performance implementations that must be audited separately.

## Evidence and limitations

It only proves greedy decoding of the integer model, with a current context limit of 1,024 tokens; the fast C++ code has no formal guarantees, the architecture is not hidden, and side channels are not covered. The baseline uses FP8 inference, and the proof does not ensure answer correctness or the absence of other training activity.

[Source](https://www.anthropic.com/research/provable-inference)
