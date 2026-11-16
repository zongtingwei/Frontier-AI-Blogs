# LLMs are making formal software verification feasible at a much larger scale

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

Anthropic partnered with Theorem to use Claude to automatically convert Google OSS-Fuzz fuzz tests into formal specifications, proving at the RISC-V assembly level that programs never crash. Within weeks they produced proofs for 239 entry points across 123 open-source libraries, generating roughly 180 million lines of Rocq proofs, finding and fixing hundreds of bugs including large-input out-of-bounds writes hard for fuzzing to reach, long-latent logic bugs, and rediscovering CVE-2026-56132. The post also covers other cases such as proving zlib's specification and verifying a Rust version of a Python interpreter.

## Practical use

Shows how to turn existing fuzz tests into provable specifications, the LLM-assisted formal verification workflow and costs (a shared workspace saved 17% of tokens), and an analysis of trust boundaries under 'proved does not mean bug-free'; proofs and semantic models are open-sourced and reusable for verifying your own projects.

## Evidence and limitations

Proofs rest on specific assumptions: single-threaded static RISC-V binaries, musl libc, inputs up to 64 MB, and a fixed Linux memory budget; not all entry points or dead code were covered, and ASan cannot detect all memory-safety issues, so bugs can still exist where specifications or machine semantics diverge from reality. The model efficiency comparison (Opus 5.5 using roughly 40% fewer tokens than Opus 5) is based on company-reported results from 36 small tasks.

[Source](https://www.anthropic.com/research/formal-verification)
