# Building agents with the Claude Agent SDK

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

The article introduces the renaming of the Claude Code SDK to the Claude Agent SDK, with the core idea of letting agents use a terminal, file system, and tools to do coding and other digital work in a computer environment. Using an email assistant example, it organizes a gather context, take action, verify results, and repeat loop, covering just-in-time retrieval, sub-agents, context compaction, and script and MCP integration. On verification, it recommends combining explicit rules, visual feedback, and representative evaluations, noting limits in LLM-judge reliability and latency.

## Practical use

Provides a concrete architectural checklist for email, research, or business assistants, helping developers build out retrieval, tool execution, and result verification around failure cases.

## Evidence and limitations

The content is mainly team deployment experience and design examples, without cross-task quantitative reliability evidence; the trade-offs among search strategies and verification methods still need assessment against actual tasks.

[Source](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk)
