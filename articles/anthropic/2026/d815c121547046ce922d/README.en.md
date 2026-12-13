# How CodeRabbit used Claude to build an agent orchestration system

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

AI code review platform CodeRabbit built an agent orchestration layer on Claude that runs a structured planning phase before code generation: it coordinates Opus, Sonnet, and Haiku models to analyze requirements and surface implicit assumptions, producing a product requirements document (PRD) teams can review before Claude Code generates an implementation plan. The motivation was a common failure pattern the team observed: code that compiles and passes tests but doesn't match the team's real intent. They also built an LLM-as-judge evaluation system for plan quality, comparing outputs with and without the planning step to measure its value.

## Practical use

Offers teams using AI coding tools a plan-before-generate workflow reference: how to make implicit requirements explicit, assign model tiers by task complexity, and build an in-house evaluation framework for planning quality. The accompanying best-practices checklist can be applied directly to improve AI coding prompts and planning.

## Evidence and limitations

This is CodeRabbit's self-reported experience in an official article series, based on internal evaluations and development processes; no rigorous controlled experiment data or quantified improvement metrics are provided. The described product features and results reflect the state at the time of the blog post and may not match the current product.

[Source](https://claude.com/resources/articles/how-coderabbit-used-claude-to-build-an-agent-orchestration-system)
