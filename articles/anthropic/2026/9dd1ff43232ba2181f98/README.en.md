# Introducing the Claude apps gateway for Amazon Bedrock and Google Cloud

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-29

The article introduces the then-new Claude apps gateway, designed to unify management of sign-in, policies, permissions, and per-user cost attribution when enterprises use Claude Code via cloud platforms. Running as a stateless container on Linux backed by PostgreSQL, the gateway centrally holds upstream credentials and integrates with enterprise identity providers, supporting policy enforcement, usage telemetry, tiered spending limits, and cross-provider routing. Anthropic states the gateway does not send inference traffic or usage data to Anthropic unless configured to use the Claude API.

## Practical use

Suitable for enterprise platform teams evaluating unified identity access, cost governance, credential management, and multi-cloud inference deployment for Claude Code.

## Evidence and limitations

This is a product architecture and feature description from the time, with no performance, reliability, or security audit results provided; deployment and telemetry collection must be operated by the enterprise itself.

[Source](https://claude.com/resources/articles/introducing-the-claude-apps-gateway)
