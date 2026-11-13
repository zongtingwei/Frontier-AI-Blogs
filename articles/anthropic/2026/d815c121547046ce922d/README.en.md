# How CodeRabbit used Claude to build an agent planning system before coding

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

CodeRabbit added a multi-model planning layer before code generation: requirements, constraints, and implicit assumptions are first organized into a team-reviewed PRD, which Claude Code then turns into a detailed implementation plan. Opus handles high-level orchestration, Sonnet organizes planning steps, and Haiku handles narrow tasks like context distillation. The team also built plan-quality evaluations comparing functionality, extra scope, and token consumption with and without planning to tune plan granularity.

## Practical use

Offers a method to reduce rework where tests pass but requirements drift: surface assumptions early, keep decision documents, and jointly evaluate planning quality against downstream code outcomes.

## Evidence and limitations

The article provides architecture and practice experience but no controlled experiment scale or quantified benefits; model task division and plan granularity must be tuned per task, and planning does not guarantee requirements gaps are eliminated.

[Source](https://claude.com/resources/articles/how-coderabbit-used-claude-to-build-an-agent-orchestration-system)
