# Common workflow patterns for AI agents—and when to use them

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

The article outlines three agent workflow patterns: sequential (for tasks with ordered dependencies), parallel (for independently executable subtasks), and evaluator-optimizer (for outputs refined iteratively against explicit criteria). The authors recommend testing a single agent first and adding orchestration complexity only when reliability, latency, or quality bottlenecks appear. Parallel tasks need a pre-designed result aggregation approach, while iterative workflows require quality thresholds, maximum iterations, and failure handling.

## Practical use

Provides directly usable selection criteria for architecture discussions, helping teams choose workflows based on task dependencies, cost, latency, and measurable quality gains.

## Evidence and limitations

This is a design guide based on the team's practice, without unified controlled experiments or quantified benefits. The value of parallel and multi-round evaluation depends on task independence, aggregation strategy, and evaluation criteria.

[Source](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them)
