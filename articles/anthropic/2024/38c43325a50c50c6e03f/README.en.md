# Building Effective Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-19

Drawing on Anthropic's experience with dozens of teams building LLM agents, the post distinguishes workflows (predefined code paths) from agents (LLM-driven dynamic decisions). It describes the augmented LLM as a building block, five workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), and when autonomous agents fit, advising to start simple and add complexity only when beneficial. An appendix covers customer support and coding agents, plus designing an agent-computer interface (ACI) through careful tool documentation, formats, and parameters.

## Practical use

Developers can match patterns to tasks: prompt chaining for fixed subtasks, routing for diverse inputs, parallelization (sectioning and voting) for multiple perspectives, orchestrator-workers for unpredictable subtasks, and evaluator-optimizer loops with clear evaluation criteria. Three tool-design tips (give the model room to think, use common internet text formats, avoid format burden) and a SWE-bench case where switching to absolute paths fixed model errors directly inform tool interface design and debugging.

## Evidence and limitations

The tool ecosystem description reflects December 2024 and has since changed; Anthropic points readers to its Claude Managed Agents materials. The patterns come from Anthropic's own and customer experience, offering engineering guidance rather than controlled-experiment findings, and results such as in customer support are vendor-reported.

[Source](https://www.anthropic.com/research/building-effective-agents)
