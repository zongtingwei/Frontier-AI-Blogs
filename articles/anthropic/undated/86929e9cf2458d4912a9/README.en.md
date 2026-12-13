# Dust case study: cutting agent costs and deepening automation with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Dust is a human-AI collaboration platform for enterprises that lets non-engineers build agents in a no-code shared workspace connecting company data and tools. According to the official case study, after adopting Claude Dust used a three-tier prompt caching strategy to raise cache-hit reads from about 30% to 65%, cutting total model spend by roughly 18% (about $10K saved per day) and increasing the per-run tool-call cap from 4-5 steps to over 8, with execution loops supporting up to 24 tool calls. Its Deep Research agent can run for over 10 minutes across data warehouses, the web, and internal sources, and the platform integrates tools as both an MCP client and server.

## Practical use

Shows how an enterprise AI platform lowers token costs for long-running agents via layered prompt caching, and documents engineering practices for deepening autonomous tool use (execution loop restructuring, MCP integration, sub-agent delegation frameworks), useful for cost optimization and orchestration design.

## Evidence and limitations

Figures are company-reported results from Anthropic's official customer case and are not independently verified, including savings and usage metrics like 70% weekly active use. The claimed rise in AI-written code share (roughly 30% to 60-90%) with Claude Code is a Dust internal estimate varying by engineer and may not generalize.

[Source](https://claude.com/customers/dust)
