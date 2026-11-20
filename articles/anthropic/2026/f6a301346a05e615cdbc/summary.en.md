---
article_id: f6a301346a05e615cdbc
source_content_hash: db025f31fd4305d7a02c282fe58fa8c085573d0a02bc0bb061ad390a48cfa6dd
source_summary_hash: ba7bb75a4850a79c27e4508d0443ef4ba4b8ec9ddcbb9e7ad4d18dce78236dcd
generated_at: '2026-11-20T00:37:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude successfully patched the bugs it found and then proved that
  there are no crashes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-20T00:38:14+00:00'
  input_hash: 5763b9f6c23fb2a2d04f162443c683adf9ff2026fb84ddf66d32c3edaf43f6ff
---

# LLMs are making formal software verification feasible at a much larger scale

Anthropic and Theorem converted OSS-Fuzz fuzz testing into specifications and used Claude to prove, at the RISC-V binary level, that 239 entry points across 123 open-source libraries crash on no input under 64MB, producing about 180 million lines of Rocq proofs and fixing hundreds of bugs found along the way, including an out-of-bounds write triggered only by a specific ~20MB input and a reproduction of CVE-2026-56132. Other cases include proving Linux kernel zlib conforms to RFC 1950 using a self-built x86 semantics, and verifying a Rust Python interpreter with Verus, which matched CPython behavior on 99.95% of 1.7 million random programs. The post also reports that a shared workspace cut agent token consumption by 17%, and Opus 5.5 completed half of 36 verification tasks with about 40% fewer tokens than Opus 5.

## Practical use

Developers can adopt the fuzz-testing-to-specification verification workflow and reuse the published Rocq proofs, RISC-V and Linux semantics, and Claude skills to verify their own code; security teams can learn a viable path to memory-safety proofs at the binary level and the boundaries of trusted components.

## Evidence and limitations

The proofs cover only single-threaded static RISC-V binaries, musl libc, inputs under 64MB, and the verified entry points, which does not mean the code is bug-free; trusted components like Rocq, the ISA, and OS semantics may still be wrong, ASan cannot detect all memory-safety issues, caller misuse of libraries is out of scope, and token costs are high. The zlib cases involve only a few libraries, and corner-case bugs found have not all been fixed upstream.

[Source](https://www.anthropic.com/research/formal-verification)
