# Claude Managed Agents Support Scheduled Deployments

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-09

The changelog says a scheduled deployment ran a Claude Managed Agents agent on a cron schedule, starting a new session and completing its task each time it fired, so users did not need to build or host a scheduler; examples included nightly data syncs, weekly compliance scans, and daily digests. Deployments could be paused, resumed, or archived at any time and triggered for extra on-demand runs, and scheduled deployments were in public beta. The same release let vaults hold environment-variable credentials so agents could use CLIs, SDKs, and other services authenticated through environment variables.

## Practical use

This supports planning recurring agent tasks, extra on-demand runs, and centralized configuration of environment-variable credentials.

## Evidence and limitations

Scheduled deployments were in public beta, and the changelog does not specify cron precision, concurrency, failure retries, or credential-permission limits.

[Source](https://claude.com/changelog/managed-agents-scheduled-deployments)
