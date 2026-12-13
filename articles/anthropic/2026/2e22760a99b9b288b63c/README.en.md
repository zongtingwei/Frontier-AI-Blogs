# New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

The blog describes two updates to Claude Managed Agents: self-hosted sandboxes let agents execute tools on your own infrastructure or hosted providers such as Cloudflare, Daytona, Modal, and Vercel, while the agent loop remains on Anthropic's infrastructure. MCP tunnels use a single outbound connection through a lightweight deployed gateway so agents can reach MCP servers on private networks without exposing public endpoints. Self-hosted sandboxes are in public beta and MCP tunnels are a research preview requiring access requests.

## Practical use

Enterprise users can learn how to run Managed Agents tool execution and private-network service connections within their own security perimeter, choose an appropriate sandbox provider, and deploy using the documentation and cookbooks.

## Evidence and limitations

At launch, self-hosted sandboxes are in public beta and MCP tunnels are in research preview; customer examples such as Amplitude, Clay, and Rogo are company-reported experiences, and feature availability may change in later releases.

[Source](https://claude.com/resources/articles/claude-managed-agents-updates)
