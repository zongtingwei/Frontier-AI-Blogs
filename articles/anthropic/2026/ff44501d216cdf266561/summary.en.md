---
article_id: ff44501d216cdf266561
source_content_hash: 15fede599c852ac4074dcb2e202c23fc015c5d194427aade73193d838742f1d7
source_summary_hash: 9e338a6b387861928933b47c81d20671e8f91519b4f689c9ba6276196aaae7e6
generated_at: '2026-11-13T10:45:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: CI and research jobs check out code two orders of magnitude faster
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 269d80d13a77f0d9dd3998abb1732aa2264df7302eecca64b78d82fa0d1ee9f8
---

# Redesigning source control at Anthropic

The article describes how Anthropic, responding to code growth from agentic programming, spent five months migrating its monorepo from Git to its own Scion system and built accompanying review tooling. Scion assumes clients are always online and reduces local data burden through server-side computation, incremental changesets, on-demand checkouts, and layered caching. Anthropic reports CPU and memory needs fell to about 1/200 of its previous Git mirror infrastructure, and code checkouts went from minutes to seconds, while engineers remain responsible for architectural tradeoffs and reviewing change intent.

## Practical use

Serves as a design reference for very large monorepos using server-side APIs, immutable object caching, sparse working copies, and incrementally derived indexes, and shows how agentic programming affects CI and review processes.

## Evidence and limitations

Performance and developer-efficiency figures are Anthropic internal reports from a special workload and model-usage budget. Scion depends on custom review, search, and CI and is not a general Git replacement.

[Source](https://www.anthropic.com/research/redesigning-source-control)
