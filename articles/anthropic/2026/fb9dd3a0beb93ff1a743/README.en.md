# Self-Hosted Sandboxes for Tool Execution in Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

The changelog says Claude Managed Agents could run tools in a sandbox controlled by the user rather than on Anthropic infrastructure, so tool execution and its files ran in a user-configured environment while the agent loop remained on Anthropic infrastructure. Users could run the sandbox on their own infrastructure or use a managed provider such as Cloudflare, Daytona, Modal, or Vercel for compute and isolation; it was in public beta and created from the Environments page in the Claude Console.

## Practical use

Teams can choose and configure the tool execution environment, compute, and isolation while retaining the hosted agent loop.

## Evidence and limitations

The feature was in public beta, and the agent loop was not self-hosted; no performance results, security assessments, or detailed setup steps are provided.

[Source](https://claude.com/changelog/managed-agents-self-hosted-sandboxes)
