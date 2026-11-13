# Agent observability on the Claude Platform

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The article announces that OpenTelemetry tracing on the Claude Platform entered public beta, covering Managed Agents, the Messages API, and the Anthropic SDK. Traces record latency, token counts, and identifiers for steps like model calls and tool use, and follow GenAI semantic conventions to send data to tools accepting standard OTLP endpoints. Teams can view agent trajectories alongside application logs and metrics for debugging, building production evaluations, and monitoring organizational usage; configuration requirements differ across integration methods.

## Practical use

Suitable for designing cross-service agent observability, helping ground quality evaluation, performance diagnosis, and usage monitoring in traceable execution records.

## Evidence and limitations

The article describes a public beta feature and does not detail data retention or sensitive-information handling. The efficiency improvements cited from Ramp come from its Reflect system's practice on some agents and cannot be attributed to the native tracing feature itself.

[Source](https://claude.com/resources/articles/agent-observability-on-the-claude-platform)
