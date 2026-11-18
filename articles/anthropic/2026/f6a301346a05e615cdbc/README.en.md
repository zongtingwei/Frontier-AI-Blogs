# Claude scales formal verification to large production-grade software

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

Anthropic, working with Theorem, used Claude to convert OSS-Fuzz fuzz tests into 'no crash on any input under 64 MB' specifications and generated RISC-V binary-level no-crash formal proofs for 239 entry points across 123 open-source libraries, amounting to roughly 180 million lines of Rocq proof code. During the process, Claude found and fixed hundreds of bugs that fuzzers struggled to reach (such as an out-of-bounds write with ~20 MB inputs), and also ran cases including specification verification of zlib and behavioral consistency between a Rust Python interpreter and CPython (99.95%). Proofs are mechanically checked by the Rocq checker, with no human review of the proofs themselves required.

## Practical use

Readers learn a full workflow for automatically converting existing fuzz tests into formal specifications and using an LLM to generate machine-code-level proofs; Anthropic has released some proofs, the RISC-V and Linux semantics, and a Claude skill that developers can reuse or apply to verify their own code, and sharing workspaces to reuse proofs cuts token costs by about 17%.

## Evidence and limitations

The proofs cover only single-threaded, statically linked musl-libc RISC-V binaries, while most real deployments run on x86/ARM with dynamically linked glibc; ASan does not detect all memory-safety issues, not all entry points are covered, and caller misuse of libraries is outside the proof scope. 'Verified' does not mean bug-free — remaining bugs could only exist in trusted components (Rocq, the semantic models, theorem statements) or outside the proof scope — and token consumption can reach hundreds of millions, so cost efficiency remains a constraint.

[Source](https://www.anthropic.com/research/formal-verification)
