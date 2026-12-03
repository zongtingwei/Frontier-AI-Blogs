---
article_id: dea91792320c30c971b1
source_content_hash: 4f36bb001deed21cdb5e281ff607b5ca210dd0a8427f696f99c056f7fc50c82e
source_summary_hash: 785ef64f067b0caca00646c97213a93b45c91c72b527a462f097e7a952856468
generated_at: '2026-12-03T01:54:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: rediscovered 11 out of 21 bugs without Claude being provided any hints
  or information
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:48+00:00'
  input_hash: 035751cf87f104ec14829ddcef5b19eb321832be4a1ccd31ae9f6d26d00159de
---

# Finding logic bugs without general-purpose bug oracles

An Anthropic team tested multiple LLM-based approaches for detecting logic bugs (software defects that violate program invariants) using a benchmark of 21 logic bugs drawn from historical fixes in SQLite, zstd, brotli, and image-png. In blind testing with no hints, agentic code review rediscovered 11/21 bugs and informal correctness proofs found 8, while LLM-assisted fuzzing and symbolic execution found zero. The team also applied these methods to find previously unknown bugs in Caliptra, macOS, the Rust compiler, and the eBPF verifier, including CVE-2026-11835, CVE-2026-43783, and CVE-2026-98041.

## Practical use

Security teams can adopt the two simple methods—agentic code review and informal correctness proofs—to review their own codebases before introducing specialized tooling. The benchmark and scoring approach (comparing behavior before and after the fix) can also be reused to evaluate bug-finding capability.

## Evidence and limitations

The evaluation uses historical bugs that some models may have memorized from training data; the blog mitigates this by comparing memorization rates with rediscovery rates but cannot fully rule it out. Findings outside the benchmark were validated by an LLM judge and deduplicated, with 127 bugs still in the reporting process, and all experiments targeted outdated code versions, reflecting model capabilities at the time rather than future performance.

[Source](https://www.anthropic.com/research/finding-logic-bugs)
