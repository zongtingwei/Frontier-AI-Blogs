---
article_id: 5cda8fddacd5c5caa58c
source_content_hash: ab9f903075b8ba3d1025f380d56138805e319d6ca29d1ff69f04b2901ee7a20c
source_summary_hash: 67b03f95d8239d9b47df4069709719647c7b848b0c2be06b78dbd57c7c74c5c6
generated_at: '2026-11-13T10:49:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Of the 984 bug reports, we manually selected 50 to review.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 329ffe795103106a53d7441b44a1a1cca9c344c8087cc3209b981021175a7471
---

# Finding bugs across the Python ecosystem with Claude and property-based testing

A research team built a Claude Code agent that infers properties that should hold from code and documentation, generates Hypothesis tests, and filters potential bugs through execution and reflection. The first phase produced 984 reports; of 50 manually selected for review, 56% were judged valid bugs and 32% worth reporting, while high-scoring reports after rating reached 86% and 81% respectively. Some fixes were merged by maintainers, though some reports were rejected due to misunderstanding of calendar semantics.

## Practical use

Demonstrates a bug-finding pipeline combining semantic inference, automated test generation, counterexample search, and human review, useful as a reference for supplementing open-source projects with edge-case testing.

## Evidence and limitations

The human-reviewed and high-scored samples were filtered, so the percentages cannot be extrapolated to all reports. Implicit semantics can cause false positives, automated fixes were not the research focus, and the model's initially proposed fixes in the examples were also incorrect.

[Source](https://www.anthropic.com/research/property-based-testing)
