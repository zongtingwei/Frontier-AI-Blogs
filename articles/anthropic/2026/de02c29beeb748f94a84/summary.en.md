---
article_id: de02c29beeb748f94a84
source_content_hash: 390829fd8d9b2f1dfbe246b15938d09f2553d9fef965f4099bdc3f211fe442db
source_summary_hash: 60bc9a8c3b6c0968ef14310403136ecd4f4130210c987dce8390a90d15644318
generated_at: '2026-12-13T12:41:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Over nearly 2,000 Claude Code sessions and $20,000 in API costs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:16+00:00'
  input_hash: 8eb11fd6d55d52162eea5d8e5b27321d66960a7606096bd357b175e70dc80bb2
---

# Building a C compiler with a team of parallel Claudes

The post describes Anthropic's agent teams experiment: 16 Claude instances working in parallel on a shared codebase, across roughly 2,000 Claude Code sessions, about $20,000 in API costs, and a two-week deadline. The result is a ~100,000-line Rust implementation of a C compiler that can build bootable Linux 6.9 for x86, ARM, and RISC-V, and passes around 99% of most compiler test suites including the GCC torture tests. The article summarizes lessons on writing high-quality tests, designing logging and progress feedback for the models, file-lock synchronization, using GCC as a known-correct oracle to split kernel compilation tasks, and setting up specialized agent roles for deduplication, performance, and documentation.

## Practical use

It offers reusable engineering practices for long-running autonomous agent teams: task locking, logging designed to avoid context pollution, --fast sampled testing, isolating parallel debugging with an oracle compiler, and continuous integration to prevent regressions. The compiler source is publicly available for testing C project compilation.

## Evidence and limitations

The capability results are officially self-reported as a stress test of capability limits. The compiler lacks 16-bit x86 code generation (x86 booting requires calling GCC), has no assembler or linker of its own, and produces code less efficient than GCC with optimizations off, so it is not a full replacement; no independent third-party verification is provided.

[Source](https://www.anthropic.com/research/building-c-compiler)
