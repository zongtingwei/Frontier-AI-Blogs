---
article_id: e1329d0c05f9370456dd
source_content_hash: a5dffbb4683b6d2b10ad4ab48ae80d4cee8ea6ca035aa9233cb3db219f2b40f1
source_summary_hash: f23ed296fb88861b6daee383568eab2cde903494381c2593566889516682d577
generated_at: '2026-11-13T10:56:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A small separate consumer process rolls the journal up into per-test
  history every few seconds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:27+00:00'
  input_hash: c810c7acc841ad585d2d7277357fc58ed6e194b18f5b19680161ee4079cc4a29
---

# Agentic Coding Is Straining CI: How Anthropic Scaled Test Impact Analysis

Anthropic reports its CI job volume grew 25x in six months, causing persistent backlogs in its test selection service, which relied on historical test results stored in-process. Scaling up, sharding by package, and daily restarts only provided temporary relief. The team eventually moved state into an in-memory data store, made stateless listener workers append result logs, and had a separate consumer aggregate test history, enabling horizontal scaling; the authors say one engineer completed the refactor in three weeks and the service has since remained stable.

## Practical use

Offers a concrete design reference for fast-growing CI systems: separate event ingestion from history aggregation, move state out of the process, and monitor input/output counts and processing latency.

## Evidence and limitations

This is a single organization's engineering experience; the distributed approach carries higher operating costs, and the load growth and development pace may not generalize. Missing historical results made selection data stale, but this does not mean the affected code went unrun in CI.

[Source](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)
