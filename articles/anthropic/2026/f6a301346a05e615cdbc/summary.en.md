---
article_id: f6a301346a05e615cdbc
source_content_hash: 4fcd83346b16123cba7c3f87cce11eec98c4cb2dc27045928f55e4dd5a6e554a
source_summary_hash: b784528557255d040a3270f849627d8825067517b61090d5e8f0c7aa9e980312
generated_at: '2026-11-21T03:17:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude successfully patched the bugs it found and then proved that
  there are no crashes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:08+00:00'
  input_hash: c0fdbf5f02caf4555b7f3a1b47482f25b80c0507735d6796ed94aa905bffd68d
---

# LLMs are making formal software verification feasible at a much larger scale

An Anthropic–Theorem experiment converted fuzz tests from Google OSS-Fuzz open-source libraries into specifications and used Claude to write Rocq formal proofs at the compiled RISC-V instruction level. Within weeks, Claude patched bugs it found in 239 entry points across 123 libraries and proved no crashes on inputs smaller than 64 MB, producing roughly 180 million lines of Rocq, and uncovered out-of-bounds reads/writes and other bugs fuzzing had missed. The post also reports spec validation for zlib and a Rust Python interpreter matching 99.95% of CPython behavior, and notes proofs are reusable and newer models use fewer tokens, amortizing cost.

## Practical use

Readers learn a concrete workflow and its constraints for turning existing test suites into formal specs and verifying real software at the binary level, plus released proofs, RISC-V and Linux semantics, and a Claude skill for evaluating or reproducing LLM-assisted formal verification.

## Evidence and limitations

Proofs cover only single-threaded static RISC-V binaries (musl libc) on Linux for specific safety properties, and rely on trusted components including fixed RISC-V and Linux process formal models, theorem statements, and the Rocq checker; verified-pass does not mean bug-free, specs may mismatch the real machine, not all entry points were verified, and ASan misses some memory safety issues. Token costs are high (hundreds of millions of tokens), and efficiency-improvement figures come from 36 small tasks.

[Source](https://www.anthropic.com/research/formal-verification)
