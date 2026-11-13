---
article_id: b8397818825a87be97b9
source_content_hash: ddd30c76e18ae5ab7a52a3e99096a4c2399674f4d1480568d1f2e85b54c61840
source_summary_hash: 6ccf4fd6f55df7b400bbb45c152a1bafb890993b2606d27cc2f941c15c1d0d35
generated_at: '2026-11-13T10:49:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We relied on held-out test sets to ensure we did not overfit
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: fd145cc4bfdd9fbfc5e33b540d88d162afeaca81315e9c342cd751256da412c5
---

# Writing effective tools for agents — with agents

The article proposes evaluation-driven agent tool development using real tasks: build a prototype, then iteratively improve using execution traces, accuracy, call counts, latency, and token consumption, with held-out test sets to check for overfitting. Core principles include selecting tools around high-value workflows, clear naming and scope, returning relevant and easily understood information, controlling context size, and refining tool descriptions, parameters, and error feedback.

## Practical use

Provides an actionable evaluation process for MCP services and agent tool design, useful for spotting redundant calls, ambiguous parameters, and inefficient outputs, and for verifying whether tool changes actually improve task completion.

## Evidence and limitations

Recommendations come mainly from Anthropic internal workflows and Claude evaluations; naming conventions and output formats may vary in effectiveness by model and task. Agent feedback may be inaccurate and should be checked against raw call records and verifiable results.

[Source](https://www.anthropic.com/research/writing-tools-for-agents)
