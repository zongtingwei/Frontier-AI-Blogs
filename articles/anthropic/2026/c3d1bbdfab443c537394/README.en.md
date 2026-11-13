# Operate Claude Managed Agents inside your security perimeter

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-12

The article introduces self-hosted Claude Managed Agents, then in private beta, which lets enterprises run the agent control service, sandboxes, credential management, and session databases on their own cloud or on-premises infrastructure, and choose the channel through which model requests are sent. The security design includes separating the execution framework from sandboxes, injecting credentials outside the sandbox, restricting reachable hosts, and exporting full session records via OpenTelemetry, while developers use the same core API as the hosted service.

## Practical use

Helps enterprises assess deployment responsibilities and data boundaries for a self-hosted agent platform, clarifying which components they operate themselves and which model requests still go to the chosen service.

## Evidence and limitations

The feature was in private beta at the time, and self-hosting does not mean model inference runs entirely locally. ZDR applies only to requests sent to Claude when the organization already has such an arrangement, and the article provides no independent security validation.

[Source](https://claude.com/resources/articles/self-hosted-claude-managed-agents)
