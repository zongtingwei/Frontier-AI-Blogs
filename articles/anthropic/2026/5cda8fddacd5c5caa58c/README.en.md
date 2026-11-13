# Finding bugs across the Python ecosystem with Claude and property-based testing

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-14

A research team built a Claude Code agent that infers properties that should hold from code and documentation, generates Hypothesis tests, and filters potential bugs through execution and reflection. The first phase produced 984 reports; of 50 manually selected for review, 56% were judged valid bugs and 32% worth reporting, while high-scoring reports after rating reached 86% and 81% respectively. Some fixes were merged by maintainers, though some reports were rejected due to misunderstanding of calendar semantics.

## Practical use

Demonstrates a bug-finding pipeline combining semantic inference, automated test generation, counterexample search, and human review, useful as a reference for supplementing open-source projects with edge-case testing.

## Evidence and limitations

The human-reviewed and high-scored samples were filtered, so the percentages cannot be extrapolated to all reports. Implicit semantics can cause false positives, automated fixes were not the research focus, and the model's initially proposed fixes in the examples were also incorrect.

[Source](https://www.anthropic.com/research/property-based-testing)
