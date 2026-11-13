# Dust enables agents to go deeper at lower cost with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This case study describes Dust's enterprise agent orchestration built around Claude, with an execution loop supporting up to 24 tool calls per run for long-running research across data warehouses, the web, and internal documents. To control repeated-context costs, the team uses three-tier prompt caching (global, workspace, user); the company reports cache-read share of input tokens rising from about 30% to 65%, total model spend down 18-19%, roughly $10,000 saved per day. The platform acts as both MCP client and server to connect tools and agents.

## Practical use

Offers concrete cost-optimization reference for long-running agents, especially layered caching, tool-call limit tuning, and enterprise integration with permissioned retrieval and auditing.

## Evidence and limitations

Cost and usage data are company-reported and influenced by traffic and context-reuse patterns; deeper tool calls don't mean higher task accuracy, and no independent reliability evaluation is given.

[Source](https://claude.com/customers/dust)
