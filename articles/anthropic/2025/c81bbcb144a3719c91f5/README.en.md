# Introducing advanced tool use on the Claude Developer Platform

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-24

The article introduces three beta features: Tool Search Tool for on-demand tool discovery and loading, Programmatic Tool Calling for orchestrating calls in code and filtering intermediate results, and Tool Use Examples for supplementing parameter conventions with examples. Officially reported figures: programmatic calling cut average token usage by 37% in specific complex research tasks, and examples raised accuracy from 72% to 90% in internal tests on complex parameter handling. Adoption is recommended incrementally based on the dominant bottleneck: context usage, orchestration complexity, or parameter errors.

## Practical use

Concrete architectural guidance for multi-tool agents: lazy loading for large tool libraries, code-based aggregation for heavy intermediate data, and a few representative examples for complex parameters.

## Evidence and limitations

Performance figures come from official internal tests or specific examples and do not generalize to arbitrary tool libraries; search and code execution add steps and examples consume tokens, so small tool sets and simple queries may not benefit.

[Source](https://www.anthropic.com/research/advanced-tool-use)
