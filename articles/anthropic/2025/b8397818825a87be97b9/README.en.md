# Writing effective tools for agents — with agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-11

The article proposes evaluation-driven agent tool development using real tasks: build a prototype, then iteratively improve using execution traces, accuracy, call counts, latency, and token consumption, with held-out test sets to check for overfitting. Core principles include selecting tools around high-value workflows, clear naming and scope, returning relevant and easily understood information, controlling context size, and refining tool descriptions, parameters, and error feedback.

## Practical use

Provides an actionable evaluation process for MCP services and agent tool design, useful for spotting redundant calls, ambiguous parameters, and inefficient outputs, and for verifying whether tool changes actually improve task completion.

## Evidence and limitations

Recommendations come mainly from Anthropic internal workflows and Claude evaluations; naming conventions and output formats may vary in effectiveness by model and task. Agent feedback may be inaccurate and should be checked against raw call records and verifiable results.

[Source](https://www.anthropic.com/research/writing-tools-for-agents)
