# An open-source spec for Codex orchestration: Symphony

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-27

Symphony turns a Linear task board into a dispatch hub for coding agents: each task gets its own workspace, agents run continuously with restart on failure, work advances according to dependencies, and humans review the results. The team encoded orchestration requirements and development process into the spec, shipped an Elixir reference implementation, and manages sessions via the Codex App Server. The team claims some teams saw a 500% increase in merged PRs in the first three weeks, while noting that vague or judgment-heavy tasks still require direct collaboration.

## Practical use

A reference for building ticket-based agent workflows, focusing on workspace isolation, task dependencies, continuous supervision, verification materials, and making implicit team processes explicit in a spec.

## Evidence and limitations

The 500% figure is a self-reported PR count change from some internal teams, not evidence of code quality or overall productivity gains, and there was no controlled study. Symphony is positioned as a minimal reference implementation that the team does not plan to maintain as a standalone product.

[Source](https://openai.com/index/open-source-codex-orchestration-symphony)
