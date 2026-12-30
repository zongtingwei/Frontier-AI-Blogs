# Writing effective tools for agents — with agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-11

Anthropic describes its methodology for writing tools for agent systems like MCP: build a quick prototype and test it in Claude Code or Claude Desktop, generate evaluation tasks from real-world use cases (with verifiable responses and optionally expected tool calls), run evaluations programmatically via a simple agentic loop while collecting metrics such as accuracy, runtime, call counts, token usage, and errors, then feed the evaluation logs to Claude Code for batch analysis and tool improvement. The company reports the principles summarized—choosing the right tools, namespace grouping, returning meaningful context, token-efficiency optimization, and prompt-engineering tool descriptions—were validated on held-out test sets from internal workspace evaluations.

## Practical use

Offers MCP server and API tool developers an evaluation-driven workflow and concrete design rules for diagnosing tool-call errors, reducing context waste, and improving agent task completion.

## Evidence and limitations

Findings come from Anthropic's internal workflow evaluations, and results vary by LLM, task, and naming conventions. The blog notes naming schemes and response structures should be chosen based on each team's own evaluations, and parameters like token limits may shift as models are updated.

[Source](https://www.anthropic.com/research/writing-tools-for-agents)
