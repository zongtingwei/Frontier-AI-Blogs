# Skills explained: How Skills compares to prompts, Projects, MCP, and subagents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

Skills are folders containing instructions, scripts, and resources that Claude discovers and loads dynamically via progressive disclosure: about 100 tokens of metadata first, full instructions (<5k tokens) on match, and attached files loaded on demand. The article positions each component: prompts give in-session instructions; Projects provide persistent background knowledge per project (200K context, with RAG expanding to roughly 10x near the limit); subagents are specialized assistants with their own context windows and tool permissions (Claude Code and Agent SDK); MCP connects external data sources. The core distinction: Projects define what to know, Skills define how to do things, MCP handles connections, and Skills handle procedural knowledge.

## Practical use

Helps choose the right Claude building block for a task: use a Skill for repeated prompts, Projects for cross-session context, subagents for independent execution with tool limits, and MCP for external data. Includes a step-by-step competitive-analysis research agent example (Project + MCP + Skill + subagents) and a five-tool comparison table that can be directly reused.

## Evidence and limitations

This is official product documentation reflecting feature and plan limitations at the time (e.g., Projects on paid plans only, subagents only in Claude Code/SDK), and availability may change with updates. The workflow example is for demonstration only, with no measured performance data.

[Source](https://claude.com/resources/articles/skills-explained)
