# Trace API Requests and Agent Sessions with OpenTelemetry

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The changelog describes a beta OpenTelemetry export feature that sends traces for Messages API requests and Claude Managed Agents sessions to any platform accepting OTLP, alongside the rest of a user's systems. Spans come from two sources: the Claude SDK emits them in Python, TypeScript, C#, Go, Java, PHP, and Ruby, while spans from the API itself require adding an OpenTelemetry destination in the Claude Console.

## Practical use

Developers and operators can route model-request and agent-execution traces into an existing observability platform to inspect call paths across systems and diagnose problems.

## Evidence and limitations

The export was in beta and required an OTLP-compatible receiver. SDK and API-originated spans required separate setup, and the post did not promise coverage for logs, metrics, or other telemetry types.

[Source](https://claude.com/changelog/opentelemetry-export-beta)
