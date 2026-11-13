# New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-09

The article introduces two features then in public beta: scheduled deployments create new sessions on cron schedules to run tasks, with pause, resume, archive, and manual additional runs; vaults manage environment variables and credentials for agents calling authenticated tools. Officially, the sandbox only holds key placeholders, with real keys injected at the network boundary into requests for approved domains, and running sessions pick up updated values on their next call.

## Practical use

Useful for understanding managed implementations of recurring reports, log monitoring, and periodic retrieval, plus CLI credential access with domain restrictions and centralized updates.

## Evidence and limitations

The content reflects the public beta state at launch; the credential mechanism mainly suits CLIs sending keys via HTTP requests, and the customer cases lack independent security audits or unified performance benchmarks.

[Source](https://claude.com/resources/articles/whats-new-in-claude-managed-agents)
