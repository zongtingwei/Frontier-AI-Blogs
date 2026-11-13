---
article_id: f6a301346a05e615cdbc
source_content_hash: 2ad67c512661e3768869ffc3cdf272cd84ba144ccee6ffbeba125517ca3fc68b
source_summary_hash: fe1e28c489487f0f0cd94335928ca49ca27e2e8521ecdc1f8c15ed865bf83c14
generated_at: '2026-11-13T10:42:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: for 239 entry points across 123 different OSS-Fuzz libraries
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: ba4de495ff33ae2b16ac2f3619f14bd4a59f5cf3ab629f62f00a0bbe77062946
---

# LLMs are making formal software verification feasible at a much larger scale

The article describes Anthropic and Theorem converting existing fuzz tests into RISC-V binary specifications, with Claude writing proofs checked by the Rocq proof checker. According to the official report, after fixing the issues found, the team proved that 239 entry points across 123 open-source libraries would not crash under the stated conditions with inputs under 64 MB, generating roughly 180 million lines of proofs; sharing existing proofs also reduced token consumption in small-scale experiments.

## Practical use

It offers a reusable method for defining safety properties from fuzz test entry points, verifying existing software at the binary level, and locating bugs through failed proofs.

## Evidence and limitations

The proofs depend on correct specifications, machine semantics, and the checker, and apply only to single-threaded static RISC-V/Linux programs under a fixed memory budget. They do not cover all entry points or all memory errors, so they cannot show that entire libraries are defect-free or that real deployments are safe.

[Source](https://www.anthropic.com/research/formal-verification)
