# Building with Claude Sonnet 5.5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-28

The post introduces Claude Sonnet 5.5, the second model in the Claude 5.5 family, describing it as smarter than Sonnet 5 and 30% faster with unchanged per-token prices, and notes most workloads could save up to 30% due to lower token usage per task. It provides a model selection table, pricing (input $2/million tokens, output $10/million tokens), a 1M context window, and other specs, and outlines five breaking changes and one response structure change when migrating from Sonnet 5. These include thinking enabled by default (disable with between_tools), tool_choice restrictions, and replacement of the computer use tool set.

## Practical use

Developers can use the guide for model selection, pricing budgets, and migration from Sonnet 5: pick Sonnet 5.5 or Opus 5.5 by task type, adjust effort tiers for agentic or latency-sensitive scenarios, and use the code examples to handle breaking changes in thinking and tool calling.

## Evidence and limitations

The content is official vendor self-reporting; performance and cost benefits (30% faster, up to 30% savings) are company-reported, and the Epic Games quote is early self-reported enterprise testing, so real results depend on the user's own evaluation. Some features (e.g., display updates, per-message effort) are beta, and model IDs and parameters should be checked against each platform's documentation.

[Source](https://claude.dev/blog/building-with-claude-sonnet-5-5)
