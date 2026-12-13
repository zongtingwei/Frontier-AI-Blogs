# Common agentic design patterns for AI agent workflows—and when to use them

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

The article describes three workflow patterns common in production: sequential workflows for multi-stage tasks with dependencies, trading latency for accuracy; parallel workflows that run independent subtasks concurrently and aggregate results, speeding completion at higher cost; and evaluator-optimizer workflows, where generation and evaluation agents iterate to improve output quality at the cost of extra tokens and time. It also briefly covers routing and orchestrator-workers patterns, and recommends starting with a single agent, then introducing more complex patterns based on task structure, latency, and cost constraints; patterns can be nested and combined.

## Practical use

Provides a selection reference for building production LLM agent systems: choose patterns based on whether tasks have dependencies, can be parallelized, or need iterative quality refinement, with practical advice on applicable scenarios, trade-offs, and stopping conditions for each pattern.

## Evidence and limitations

The content is experiential guidance from the Claude team based on work with dozens of teams—an engineering-practice reference rather than empirical research conclusions. Concrete effects (latency, cost, quality gains) must be measured in one's own context, as the article offers no quantitative data.

[Source](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them)
