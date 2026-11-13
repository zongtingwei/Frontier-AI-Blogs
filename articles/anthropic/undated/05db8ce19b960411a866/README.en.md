# Greptile builds truly agentic code review with Claude Agent SDK

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Greptile replaced fixed pipeline orchestration with the Claude Agent SDK, letting its code review agent autonomously investigate similar functions, commit history, and pull request context based on new leads. The system ran on Opus 4.5 at the time, using sub-agents to retrieve team conventions and project memory and hooks to ensure every changed file is checked; the company reports a cache hit rate near 90%, lowering costs and freeing the engineering team to focus on review tooling.

## Practical use

Gives concrete design guidance for code review agents: combine dynamic investigation and contextual memory with deterministic file-coverage checks, and use caching to control deployment costs.

## Evidence and limitations

Cache hit rate does not indicate defect detection rate; cost and development speedup are mostly company-reported, and anecdotal defect cases and customer testimonials cannot substitute for systematic accuracy, false-negative, and false-positive evaluation.

[Source](https://claude.com/customers/greptile)
