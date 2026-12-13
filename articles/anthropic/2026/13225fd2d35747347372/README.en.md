# Building agents: When to fold subagents into your main agent loop

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

This blog shares an architecture lesson from the Claude Platform: in most enterprise deployments, a single agent loop with progressive disclosure of skills and tools (showing short descriptions first, loading full content on demand) often outperforms an orchestrator-subagent design, with lower cost and latency. It lists three cases where subagents should be kept (context bloat degrading performance, parallel task processing, and conflicting instructions), and proposes a phased migration approach: build an end-to-end evaluation set first, convert subagents into MCP tools and skills, then compare evaluations one by one.

## Practical use

It can be used to assess simplification directions for enterprise multi-agent systems: first establish an evaluation baseline, then merge domain subagents by coupling level, turn prompts into skills, convert API calls into tools, and have a small central team maintain the system prompt and end-to-end quality. The blog's migration kit and /claude-api skills series (build-eval, prompt-audit, hillclimb, cost-optimize) can assist with running evaluations and optimization.

## Evidence and limitations

The conclusions are based on comparisons and self-reported data from Anthropic's Applied AI team across several enterprise deployments (e.g., one customer measured a roughly 2x faster runtime with the single-loop approach compared to a multi-agent framework); these are empirical recommendations rather than systematic experimental findings. Effectiveness depends on model capability and the specific scenario, and the blog itself stresses that architecture decisions should be made after measuring each case individually.

[Source](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
