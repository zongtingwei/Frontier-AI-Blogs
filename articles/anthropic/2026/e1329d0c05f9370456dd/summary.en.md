---
article_id: e1329d0c05f9370456dd
source_content_hash: d3ccbb85e70e520cb9dde4bdebe260e736363a387bd6851ea1c943ccaa53ea83
source_summary_hash: 4f6b793c433350c81f76148d1235f02a38f98109c887a2459a25db727af3a972
generated_at: '2026-12-13T12:40:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This all led to a 25x increase in CI jobs over a six month period
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:45+00:00'
  input_hash: 53074f9b96fcc1e7acf1b1806bce77b2682eea91ad3ac498851c285b76518689
---

# Agentic coding is straining CI. Here's how we scaled test impact analysis at Anthropic

Anthropic describes how its test impact analysis service (a listener recording results and a selector deciding which tests a PR runs) repeatedly buckled after CI jobs grew 25x in six months and repo tests grew 10x. Three quick fixes each failed—doubling machine cores lasted about 70 days, sharding by package 29 days, and daily restarts less than a day. Following Claude's suggestion, one engineer rebuilt it in three weeks as a stateless distributed architecture (listeners append to an in-memory journal, with separate consumer processes aggregating per-test history every few seconds), after which the service stayed stable.

## Practical use

Offers a reference for teams facing exponential CI load from agent-driven code generation: avoid single-instance critical services, move state out of process early, add observability (e.g., monitoring listener lag with Claude long-session alerting), and plan capacity for 25x load.

## Evidence and limitations

Data comes from Anthropic's internal engineering practice; team size, codebase traits, and load curves differ from other organizations. Efficiency claims (e.g., redesign cut from about a quarter to three weeks) are author-reported without independent verification, and the fix survival times (70, 29, under 1 day) reflect that specific load at the time.

[Source](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)
