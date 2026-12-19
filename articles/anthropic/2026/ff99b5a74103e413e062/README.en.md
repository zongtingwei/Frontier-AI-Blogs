# Progress on FlashProve: New features and improved efficiency

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

Anthropic's open-source zero-knowledge provable-inference research prototype FlashProve has a new version. It adds architecture hiding: providers use a domain-specific language, FlashCard, to publish a class of model architectures without revealing which one is used, demonstrated by hiding whether Llama 4 Maverick or NVIDIA Nemotron 3 Super was used; it also supports proofs that safety guards (linear probes and LLM-based guards) ran. Efficiency improved up to 30x over the previous version, reaching 3,680 tokens per second per H100 for 1k-token requests (2,900 with architecture hiding), with support for requests up to 8k tokens (short context) and 256k tokens (long-context fast variant), plus a research proof of concept for bf16 weight commitments and a Rust fast verifier whose core logic is formally verified with Aeneas.

## Practical use

Shows the current technical approach and performance scale of zero-knowledge inference proving, such as verification taking 0.3–0.6 seconds on a single CPU core for 1k tokens, and real costs of 6–16x to 160–190x versus vLLM serving under synthetic load. Useful for assessing provable inference for auditing, restricting data exfiltration, and verifying served models.

## Evidence and limitations

The protocol is still a research prototype with no independent security audit; proofs only guarantee replies are close to the committed model rather than token-for-token identical, so attackers can manipulate outputs within the closeness range, and 4-bit quantized models typically pass verification on English tests, meaning proofs cannot detect quantization. GPU prover hiding is only tested, not proven in Lean, with replies and timing potentially still identifying the model; the bf16 variant uses custom rounding rules that do not reproduce GPU floating-point ops; deviation measurements come from a single run of one model and code-like text may fare worse; architecture hiding slows proving by about 21%.

[Source](https://www.anthropic.com/research/progress-on-flashprove)
