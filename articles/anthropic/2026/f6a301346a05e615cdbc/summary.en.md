---
article_id: f6a301346a05e615cdbc
source_content_hash: 636ff350641cd03ffb155912cf333564a6417c9082dc57e4dfc92c15af8ecc5b
source_summary_hash: d720b5c8929afcb5e6f3c4b8d21e6b957e8a4099091cbf81c9eb1da9f989672c
generated_at: '2026-12-22T05:58:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Using Claude, we proved security properties at the assembly
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:44+00:00'
  input_hash: 2f46c273a45250c3f69174e6db99f8ae852a6e3b5460a9be26a996c91386f3d3
---

# LLMs Make Formal Software Verification Feasible at Much Larger Scale: Using Claude to Prove Assembly-Level Security Properties for 123 Open Source Libraries

Anthropic and Theorem converted OSS-Fuzz fuzz testing into formal "tests never crash" specifications and used Claude to write Rocq proofs at the compiled RISC-V assembly level. Within weeks, after Claude patched discovered vulnerabilities, they proved that 123 open source libraries and 239 entry points do not crash on any input under 64 MB (including ASan crashes), producing roughly 180 million lines of Rocq code, with individual proofs typically around 600,000 lines. The process found vulnerabilities that fuzzing struggles to trigger, such as an out-of-bounds underflow write with a specific ~20 MB input layout, an out-of-bounds read requiring 64 MB input and 2 GB of memory, and CVE-2026-56132 in libexpat.

## Practical use

Readers can learn how to convert existing fuzz testing into provable specifications, verify C/C++ libraries directly at the binary level without rewriting code, and understand the concrete boundaries of the trust components (RISC-V/Linux formal semantics, the Rocq checker). Developers can reuse the published proofs and the Claude skill to verify their own code with this workflow.

## Evidence and limitations

The proofs apply only to single-threaded, statically linked musl libc RISC-V binaries on Linux with inputs capped at 64 MB, while most people actually run these libraries on x86/ARM with dynamically linked glibc. Formal verification does not mean bug-free: remaining vulnerabilities could reside in the specifications, semantic models, or the Rocq checker; ASan cannot detect all memory safety issues; not every entry point per library or caller misuse scenarios were covered; and vulnerability counts and patching results are project self-reported.

[Source](https://www.anthropic.com/research/formal-verification)
