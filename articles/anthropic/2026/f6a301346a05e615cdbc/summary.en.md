---
article_id: f6a301346a05e615cdbc
source_content_hash: b0e1dbbba706b5cb304f4ebfcf3bb3f430bf34ccf1249bbb175e4055c0f3838d
source_summary_hash: 67e086f7a17173371926af2c8df9773bc2d94c3ecc382549157b5d0e11f8a1d0
generated_at: '2026-11-18T03:11:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we proved security properties at the assembly code level (RISC-V) in
  over 100 real-world open-source software libraries
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:12:08+00:00'
  input_hash: 8a322fc9fe5ff153ed880402439606b01f88718fceeb0996eaec4269e5d1636d
---

# Claude scales formal verification to large production-grade software

Anthropic, working with Theorem, used Claude to convert OSS-Fuzz fuzz tests into 'no crash on any input under 64 MB' specifications and generated RISC-V binary-level no-crash formal proofs for 239 entry points across 123 open-source libraries, amounting to roughly 180 million lines of Rocq proof code. During the process, Claude found and fixed hundreds of bugs that fuzzers struggled to reach (such as an out-of-bounds write with ~20 MB inputs), and also ran cases including specification verification of zlib and behavioral consistency between a Rust Python interpreter and CPython (99.95%). Proofs are mechanically checked by the Rocq checker, with no human review of the proofs themselves required.

## Practical use

Readers learn a full workflow for automatically converting existing fuzz tests into formal specifications and using an LLM to generate machine-code-level proofs; Anthropic has released some proofs, the RISC-V and Linux semantics, and a Claude skill that developers can reuse or apply to verify their own code, and sharing workspaces to reuse proofs cuts token costs by about 17%.

## Evidence and limitations

The proofs cover only single-threaded, statically linked musl-libc RISC-V binaries, while most real deployments run on x86/ARM with dynamically linked glibc; ASan does not detect all memory-safety issues, not all entry points are covered, and caller misuse of libraries is outside the proof scope. 'Verified' does not mean bug-free — remaining bugs could only exist in trusted components (Rocq, the semantic models, theorem statements) or outside the proof scope — and token consumption can reach hundreds of millions, so cost efficiency remains a constraint.

[Source](https://www.anthropic.com/research/formal-verification)
