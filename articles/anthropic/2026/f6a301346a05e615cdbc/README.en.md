# LLMs are making formal software verification feasible at a much larger scale

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

The blog describes a collaboration between Anthropic and Theorem that converts OSS-Fuzz fuzz testing into RISC-V binary-level specifications, with Claude generating Rocq formal proofs. After Claude patched the vulnerabilities found over several weeks, they proved that 123 open-source libraries with 239 entry points cannot crash on any input within 64 MB, producing roughly 180 million lines of Rocq. The process surfaced long-undetected bugs such as out-of-bounds reads/writes, including an underflow requiring about 20 MB of input and the rediscovery of CVE-2026-56132.

## Practical use

Shows how existing fuzz testing can be turned into provable specifications with automated proof generation, and provides proof scripts, RISC-V/Linux semantics, a Claude skill, and an expert-review PDF for developers to reuse or verify against their own code. It also reports measured data on proof reuse across programs (a shared workspace saving 17% of tokens) and declining token consumption in newer models.

## Evidence and limitations

The proofs rest on assumptions limited to single-threaded static RISC-V binaries, musl libc, and Linux; ASan does not detect all memory-safety issues, not all entry points were covered, and caller misuse is out of scope. A 'no-crash proof' does not mean bug-free, since residual errors could lie in the Rocq checker, the RISC-V/Linux semantics, or the specifications themselves; other cases (a zlib specification proof, a Rust Python interpreter at 99.95% conformance, PDF reader vulnerability counts) are blog self-reported figures.

[Source](https://www.anthropic.com/research/formal-verification)
