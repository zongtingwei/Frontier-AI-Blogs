# Progress on FlashProve: New features and improved efficiency

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

Anthropic released an updated version of FlashProve, its open-source research prototype for inference attestation, which proves that a reply is consistent with a pre-committed model without revealing the weights. The new version adds architecture hiding (publishing only one architecture class via the FlashCard DSL) and safety-guard proofs, raises proof throughput up to 30x over the previous version (up to 3,680 tokens/second per H100 for 1k-token requests), supports contexts up to 256k tokens, and includes a research proof of concept for bf16 weight commitments. The protocol relies only on BLAKE2b hashes in the random oracle model, and core properties are formally verified in Lean.

## Practical use

It explains the technical approach and performance data for zero-knowledge provable inference, useful for assessing the feasibility and cost of provider-side verifiable inference, limiting data leakage, detecting model substitution, and proving that safety guards ran.

## Evidence and limitations

It remains a research prototype without independent security auditing. Proofs only indicate the reply is close to the committed model rather than token-for-token identical, leaving room for subtle manipulation; 4-bit quantized models passed verification in English tests. GPU-code hiding is only tested, not Lean-proved; replies and timing may still identify the model, and Fiat–Shamir security conditions remain an open research question.

[Source](https://www.anthropic.com/research/progress-on-flashprove)
