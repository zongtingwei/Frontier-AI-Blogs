# Building agents with the Claude Agent SDK

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic's official article announces that the Claude Code SDK has been renamed the Claude Agent SDK, with the core design principle of giving agents a computer (terminal, file read/write, bash) so they can work like a programmer. Using an email agent as an example, it explains the agentic loop: gathering context (agentic search, subagents, compaction), taking action (tools, code generation, MCP integration), and verifying work (rules, visual feedback, LLM as judge), plus advice on testing and improving agents.

## Practical use

Developers can follow the article's agentic loop framework to design their own agents: start with agentic search rather than semantic search, use subagents for parallelism with isolated context, achieve self-verification through rules and screenshot feedback, and improve tools and build evaluation sets based on failure cases.

## Evidence and limitations

The content is official best practices and example scenario descriptions; the email agent and similar examples are design illustrations rather than measured results. Efficiency and reliability claims reflect official experience sharing without independent evaluation data.

[Source](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk)
