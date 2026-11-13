---
article_id: 0b59bf56664fec1a5b88
source_content_hash: 33ce1912e236c92d9c61acdf335b7cbb196bb20a207f434725fb68b3c75bc8d6
source_summary_hash: 5169f9b31c941fbdad0d2ee4b1f7022050bbc31a7839de27a929071b33b59012
generated_at: '2026-11-13T10:46:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: many applications using Claude Platform can cut costs without giving
  up performance with three fixes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 4fe4bc38e61c8f1321b2405d7833410f325695c837b68028237810ec4d4bb0b2
---

# Reducing cost and improving performance with Claude Platform

The article presents three cost-optimization approaches: increasing prompt cache hit rates, cleaning up stale or redundant instructions after model upgrades, and calibrating reasoning effort per task. It explains how stable prefixes, cache TTLs, and tool definitions affect costs, and describes claude-api skill commands available at the time for prompt auditing, configuration search, and combined cost optimization. Official results on four public benchmarks report roughly 24% to 73% cost reductions, with accuracy or pass rates on some tasks essentially unchanged.

## Practical use

Can be used to design an API cost-troubleshooting workflow: first locate cache and token overheads, then use task evaluations to compare prompts, models, and effort settings, keeping an independent test set to verify results.

## Evidence and limitations

Results come from vendor-specified benchmarks, model versions, and configurations and cannot be directly extrapolated to other applications. Some gains depend on batching, pricing at the time, and cache conditions, and the evaluations include later updates.

[Source](https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform)
