# FlashProve: a zkSNARK prototype system for provable inference in large language models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

Anthropic released the open-source FlashProve system, which uses zkSNARKs to let model providers prove that a response genuinely came from a specified model without revealing the weights. On the 4-bit quantized 400B-parameter MoE model Llama 4 Maverick, a single H100 GPU generates proofs at around 110 tokens/second, with a proof size of about 19 MB per 1024-token request and GPU overhead roughly 70–95x that of vLLM native inference, while verification takes only seconds to a dozen-plus seconds on CPU. The system splits offline commitment from online proving, formalizes completeness, soundness, and zero-knowledge properties in Lean, and publishes code, Lean proofs, and documentation under Apache 2.0.

## Practical use

Useful for assessing whether provable inference is feasible for tamper detection, model approval compliance, and text provenance authentication; developers can reproduce or improve the system from the open-source code, Lean formal proofs, and technical report, and the formalized part can help audit cryptographic protocol claims.

## Evidence and limitations

This is a research prototype, not a complete research result: the fast execution code has no formal guarantees; proofs cover integer models and greedy decoding, while floating-point implementations or sampled decoding may diverge; only MoE architectures are supported and the model architecture is not hidden; context is limited to 1024 tokens; and side-channel attacks are not considered. The performance figures are officially self-reported measurements for a specific configuration, and the early prototype was built on the VerInf project before being rewritten with a different proof system.

[Source](https://www.anthropic.com/research/provable-inference)
