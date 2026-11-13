# New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

Managed Agents now supports self-hosted sandboxes: tools execute in environments owned by the enterprise or chosen providers, with the enterprise controlling compute, runtime images, and security policies, while orchestration, context management, and error recovery remain on Anthropic's infrastructure. MCP tunnels use a lightweight, enterprise-deployed gateway to establish outbound connections so agents can reach private services without public endpoints or new inbound rules; at the time, sandboxes were in public beta and tunnels in research preview.

## Practical use

Helps enterprises distinguish the deployment boundary between agent orchestration and tool execution and evaluate ways to connect private databases, internal APIs, and custom compute environments.

## Evidence and limitations

Self-hosted sandboxes do not mean the model and full agent system run locally; the provided text does not detail data flows for inference requests and tool results, and no independent security audits or unified performance testing across providers are given.

[Source](https://claude.com/resources/articles/claude-managed-agents-updates)
