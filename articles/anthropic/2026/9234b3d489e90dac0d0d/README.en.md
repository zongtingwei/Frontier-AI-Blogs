# Appendix to the Report on LLM-Based Formal Software Verification: Proof Scope, Scale, and Evaluation Setup

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/5f6c6c3f4c086d6d7b7106e914af768bf27cadaad2267c8d11196662b5ff1f6a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-22

The appendix describes three verification efforts: the OSS-Fuzz proofs directly interpret RISC-V Linux binaries and require that, for every input smaller than 64 MiB and every memory layout, both ASan-instrumented and ordinary versions avoid faults, aborts, and unmodeled behavior while producing identical read/write events, exit behavior, and filesystem states. In the Python interpreter experiment, Claude implemented all 17 tiers in safe Rust and used Verus and Z3 to prove conformance to formal semantics based on λπ; agreement between those semantics and CPython was checked only empirically using over 1.7 million mostly random programs, and of seven bugs injected into an early version, five escaped random testing while all seven caused the proofs to fail. The OSS-Fuzz project generated roughly one billion lines of Rocq proofs, with about 180 million lines included in checker-accepted proofs; a single completed proof comprised roughly 600,000 lines across 1,400 files and took 30 minutes to several hours to check, while the 36 model-comparison tasks simplified real entry points, capped inputs at 64 bytes, replaced the actual runtime with a roughly 100-instruction mini-ASan, and contained 283–2,491 instructions per program.

## Practical use

The appendix helps readers assess exactly which binary behaviors the proofs guarantee, reproduce the interpreter and reduced-task designs, and estimate the scale and costs of proof generation, checking, and subsequent maintenance.

## Evidence and limitations

Program equivalence does not cover performance and cannot distinguish different crash causes or a crash in one version from a silent infinite loop in the other; the correspondence between the formal semantics and CPython has not been formally proved. The proofs remain lengthy with limited reuse, scalability to more complex programs is uncertain, and the 36 reduced tasks do not directly represent the difficulty of full OSS-Fuzz verification.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/6867eadf760258fa8b42a504600cd3c036d16358.pdf)
