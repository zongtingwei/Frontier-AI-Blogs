# The evolution of agentic surfaces: building with Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-10

The blog introduces Anthropic's Claude Managed Agents, a set of composable APIs for building and deploying production-grade agents. Its core architecture decouples the agent harness that calls Claude from the sandbox where code executes, connecting the two via an append-only session event log, with supporting features including Vaults credential management, session persistence, and observability. Anthropic reports that this architecture cuts first-token latency by about 60% at the median (p50) and over 90% in the slowest cases (p95); cited customers include Notion, Rakuten, Sentry, Asana, and Atlassian.

## Practical use

Helps developer teams understand the architectural evolution from API to Agent SDK to Managed Agents, and the operational concerns of deploying agents in production: harness hosting, session management, execution isolation, credential security, and observability. Readers can use it to evaluate whether to outsource harness maintenance to a managed service and to learn about configuration options such as self-hosted sandboxes, MCP tunnels, and Vaults.

## Evidence and limitations

Latency figures come from Anthropic's own testing, and customer efficiency claims (e.g., Notion reducing roughly twelve hours of work to twenty minutes) are company-reported and independently unverified. The blog is a product introduction with no third-party benchmarks or cross-model comparison details.

[Source](https://claude.com/resources/articles/building-with-claude-managed-agents)
