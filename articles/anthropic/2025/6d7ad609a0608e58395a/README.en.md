# Effective context engineering for AI agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

The article defines context engineering as the ongoing curation of information needed for reasoning across system prompts, tools, external data, and interaction history, noting that more context can degrade retrieval and reasoning accuracy. Practical advice includes clear but not overly granular instructions, minimal tools, representative examples, and lightweight references such as file paths for on-demand loading. For long tasks, it compares compaction, structured note-taking, and sub-agent architectures, weighing information retention, retrieval speed, and context isolation by task.

## Practical use

Provides a framework for context budgeting and debugging agent failures, applicable to trimming redundant tool results, designing persistent memory, and choosing state management for long-running tasks.

## Evidence and limitations

The content is mostly engineering experience and methodology, without full comparisons of strategies on a common task suite. Compaction can lose key information, and runtime retrieval adds latency and depends on tool design.

[Source](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
