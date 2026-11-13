# The evolution of agentic surfaces: building with Claude Managed Agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-10

The article traces the evolution from single-turn APIs and self-built execution loops to the Agent SDK and Claude Managed Agents, focusing on production concerns of state, scaling, credentials, and observability. Managed Agents separate agent control logic from the code-execution sandbox, connected by a persistent event log, and add credential vaulting, session recovery, and self-hosted sandbox capabilities. Official internal testing claims first-token latency dropped about 60% at p50 and over 90% at p95, with customer launch cases cited.

## Practical use

Helps compare the engineering trade-offs of self-built loops, SDKs, and managed services, and understand designs for credential isolation, resumable sessions, and private-network tool access.

## Evidence and limitations

Latency figures are official internal tests without full benchmark configurations, and customer time savings and launch speed are case anecdotes. Self-hosted sandboxes control where code executes but do not mean model inference runs in the customer's environment, and credential isolation does not eliminate all security risks.

[Source](https://claude.com/resources/articles/building-with-claude-managed-agents)
