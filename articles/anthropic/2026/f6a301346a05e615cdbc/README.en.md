# LLMs are making formal software verification feasible at a much larger scale

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

An Anthropic–Theorem experiment converted fuzz tests from Google OSS-Fuzz open-source libraries into specifications and used Claude to write Rocq formal proofs at the compiled RISC-V instruction level. Within weeks, Claude patched bugs it found in 239 entry points across 123 libraries and proved no crashes on inputs smaller than 64 MB, producing roughly 180 million lines of Rocq, and uncovered out-of-bounds reads/writes and other bugs fuzzing had missed. The post also reports spec validation for zlib and a Rust Python interpreter matching 99.95% of CPython behavior, and notes proofs are reusable and newer models use fewer tokens, amortizing cost.

## Practical use

Readers learn a concrete workflow and its constraints for turning existing test suites into formal specs and verifying real software at the binary level, plus released proofs, RISC-V and Linux semantics, and a Claude skill for evaluating or reproducing LLM-assisted formal verification.

## Evidence and limitations

Proofs cover only single-threaded static RISC-V binaries (musl libc) on Linux for specific safety properties, and rely on trusted components including fixed RISC-V and Linux process formal models, theorem statements, and the Rocq checker; verified-pass does not mean bug-free, specs may mismatch the real machine, not all entry points were verified, and ASan misses some memory safety issues. Token costs are high (hundreds of millions of tokens), and efficiency-improvement figures come from 36 small tasks.

[Source](https://www.anthropic.com/research/formal-verification)
