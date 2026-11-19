# Operate Claude Managed Agents inside your security perimeter

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-12

Anthropic announced self-hosted Claude Managed Agents (private beta) letting enterprises run the agent harness, sandboxes, credential vaults, and session history entirely in their own cloud or on-premise environments, with a choice of where model requests go: Anthropic, Amazon Bedrock, Google Agent Platform, Microsoft Foundry, or their own gateway. The architecture follows four principles: separating the brain (harness) from the hands (sandbox), keeping credentials out of the sandbox, restricting network access via allowlists, and exporting full session records via OpenTelemetry.

## Practical use

Helps security and platform teams that need to run unattended agents (e.g., fixing builds, testing releases, triaging alerts) in their own environment evaluate deployment options; developers can learn about the same core API as the managed version plus compliance options like zero data retention (ZDR) and bring-your-own keys.

## Evidence and limitations

The feature was in private beta, requiring contact with the Anthropic customer team for access. The post is an official product announcement with no real deployment cases or performance data.

[Source](https://claude.com/resources/articles/self-hosted-claude-managed-agents)
