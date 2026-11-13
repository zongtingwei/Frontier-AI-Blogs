---
article_id: c81a6df7e20281231b7c
source_content_hash: d74b8003f3c254c35ed3b3f5940344f076c48f51347dc67a0a79022b06c31dc7
source_summary_hash: 238291af41db7e87b825c7209b9868fd5cd07f8d7c56c7767de792b3ee6a43ec
generated_at: '2026-11-13T10:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reaching sub-percent agreement with the reference CLASS implementation
  across its various outputs.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: a9b355191365aceeda41537b957a1065870a7deb893079e034e30ad7d2079b62
---

# Long-running Claude for scientific computing

Using Opus 4.6 to develop a JAX cosmological Boltzmann solver, the article describes a multi-day scientific programming workflow: explicit goals, maintained progress and failure logs, testing against reference implementations, and coordination via Git and continuous execution loops. The author reports the project reached sub-percent agreement with the reference CLASS implementation across various outputs within days. Development still missed issues by testing only a single parameter point, and results did not meet requirements across all applicable ranges.

## Practical use

A workflow reference for rewriting, porting, and debugging numerical software with clear success criteria and reference implementations, emphasizing verifiable goals and retaining failure lessons across sessions.

## Evidence and limitations

This is a single development case with author-reported results, and the solver is not production-grade; the originally set full feature parity and 0.1% precision targets cannot be considered complete, and no general scientific-speedup figure can be inferred.

[Source](https://www.anthropic.com/research/long-running-claude)
