---
article_id: ef13b517c919ea7685e4
source_content_hash: 50e412f96bf1d69334736e5aabf5cf30facc9da9dfb230be58a71c326af1d7ee
source_summary_hash: 41a7f01e00ca14b9c031e47fe5bf9fed68f6834e6574c395055e7aa4228d9e1a
generated_at: '2026-11-24T06:04:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across 2 billion requests we saw only 60 server errors, and we never
  had to roll back
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:38+00:00'
  input_hash: feb4c745ef4c1e20208f0a2b3e3cdce6525926e8fbbd435f3623961ab44e88a3
---

# Using a "chaos loop" to harden the Claude Docs launch: 60 server errors across billions of requests

Anthropic describes how, in the three weeks before the Claude Docs launch, Claude Code sessions acted as coordinators (with up to 30 subagents) continuously running load-testing and fault-injection loops in a production-mirror staging environment: picking scenarios, running tests, reading Datadog telemetry, proposing fixes, deploying, and rerunning. Services were written in Rust with minimal dependencies to reduce signal noise from garbage collection so Claude could attribute failures accurately. After the September 16 launch, over 4.6 million documents were created in the first week, with only 60 server errors across 2 billion requests and no rollbacks; memory optimizations cut large-document usage from about 3GB to about 180MB and required pods from over 500 to about 50, at roughly $125,000 in inference costs, with the author estimating $3,000–$10,000 for a small team over a similar two-week iteration (not actually verified).

## Practical use

Shows how to build a Claude-driven long-running autonomous hardening loop: give Claude telemetry access, have it generate and execute load and chaos scripts in staging, gate irreversible changes like database schemas behind human approval, and state technical invariants. It also provides a five-step checklist and cost estimates for small teams to replicate the process, plus the prompting strategy of asking Claude for outcomes rather than individual tasks.

## Evidence and limitations

The data is Anthropic self-reported, based on a single internal project and an internal research model (the author says roughly equivalent to Claude Fable 5.2), with no controlled experiments. Cost figures are based on public list prices and the small-team estimate is speculative and untested; the choice of Rust over other languages was not compared, and the massive launch scale means infrastructure costs and practices may not generalize to ordinary projects.

[Source](https://claude.dev/blog/chaos-loop-claude-docs-launch)
