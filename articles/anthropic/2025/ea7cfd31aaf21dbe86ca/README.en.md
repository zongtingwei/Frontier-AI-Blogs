# How we built our multi-agent research system

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-13

The article describes the multi-agent architecture behind Claude Research's move from prototype to production: a lead agent decomposes questions, parallel subagents search and compress information, and results are synthesized with citations. Anthropic reports a 90.2% improvement over single-agent performance on internal research evaluations, but multi-agent token consumption is about 15x that of normal chat. It also shares engineering lessons on task delegation, tool design, result evaluation, checkpoint recovery, and deployment coordination, stressing fit for high-value, parallelizable information research.

## Practical use

An actionable reference for building research agents, including clear subtask boundaries, budget allocation by complexity, combining automatic and human evaluation, and saving intermediate state to resume long tasks.

## Evidence and limitations

The performance gain comes from Anthropic's internal evaluation and is not a universal gain across all tasks. High token cost, synchronous waiting, and coordination requirements limit applicability to tasks with strong dependencies and shared context.

[Source](https://www.anthropic.com/research/multi-agent-research-system)
