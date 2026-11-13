---
article_id: 9234b3d489e90dac0d0d
source_content_hash: 18933caa4ce97e88334fc45d0bd9f7ff2682d40f3e46467392e2e17ed968bae9
source_summary_hash: 7a2076e643792b8501cdea0dee675a4b354b7d4258d4de1157c5fc80fb7b1822
generated_at: '2026-11-13T15:20:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Claude built the full interpreter, with all 17 tiers, and proved
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: 207d2eeb33cbf401dfcfecc451e7e260f40f126577b409cc8356a9cb94de0a0b
---

# Appendix to the Report on LLM-Based Formal Software Verification: Proof Scope, Scale, and Evaluation Setup

The appendix describes three verification efforts: the OSS-Fuzz proofs directly interpret RISC-V Linux binaries and require that, for every input smaller than 64 MiB and every memory layout, both ASan-instrumented and ordinary versions avoid faults, aborts, and unmodeled behavior while producing identical read/write events, exit behavior, and filesystem states. In the Python interpreter experiment, Claude implemented all 17 tiers in safe Rust and used Verus and Z3 to prove conformance to formal semantics based on λπ; agreement between those semantics and CPython was checked only empirically using over 1.7 million mostly random programs, and of seven bugs injected into an early version, five escaped random testing while all seven caused the proofs to fail. The OSS-Fuzz project generated roughly one billion lines of Rocq proofs, with about 180 million lines included in checker-accepted proofs; a single completed proof comprised roughly 600,000 lines across 1,400 files and took 30 minutes to several hours to check, while the 36 model-comparison tasks simplified real entry points, capped inputs at 64 bytes, replaced the actual runtime with a roughly 100-instruction mini-ASan, and contained 283–2,491 instructions per program.

## Practical use

The appendix helps readers assess exactly which binary behaviors the proofs guarantee, reproduce the interpreter and reduced-task designs, and estimate the scale and costs of proof generation, checking, and subsequent maintenance.

## Evidence and limitations

Program equivalence does not cover performance and cannot distinguish different crash causes or a crash in one version from a silent infinite loop in the other; the correspondence between the formal semantics and CPython has not been formally proved. The proofs remain lengthy with limited reuse, scalability to more complex programs is uncertain, and the 36 reduced tasks do not directly represent the difficulty of full OSS-Fuzz verification.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/6867eadf760258fa8b42a504600cd3c036d16358.pdf)
