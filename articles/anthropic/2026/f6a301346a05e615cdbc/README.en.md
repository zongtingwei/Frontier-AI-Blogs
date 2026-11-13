# LLMs are making formal software verification feasible at a much larger scale

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

The article describes Anthropic and Theorem converting existing fuzz tests into RISC-V binary specifications, with Claude writing proofs checked by the Rocq proof checker. According to the official report, after fixing the issues found, the team proved that 239 entry points across 123 open-source libraries would not crash under the stated conditions with inputs under 64 MB, generating roughly 180 million lines of proofs; sharing existing proofs also reduced token consumption in small-scale experiments.

## Practical use

It offers a reusable method for defining safety properties from fuzz test entry points, verifying existing software at the binary level, and locating bugs through failed proofs.

## Evidence and limitations

The proofs depend on correct specifications, machine semantics, and the checker, and apply only to single-threaded static RISC-V/Linux programs under a fixed memory budget. They do not cover all entry points or all memory errors, so they cannot show that entire libraries are defect-free or that real deployments are safe.

[Source](https://www.anthropic.com/research/formal-verification)
