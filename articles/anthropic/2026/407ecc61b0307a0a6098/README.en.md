# Workload Authorization Grant: an open standard for secure agent access

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

The post introduces Workload Authorization Grant (WAG), an open standard Anthropic helped develop that builds on OAuth to issue each agent short-lived, traceable credentials with scoped permissions, replacing shared API keys or service accounts. WAG has been submitted as an IETF draft co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity. The post reports support in Claude Tag (public beta) and Claude Managed Agents (private beta), MCP servers from Datadog and PostHog, and Defakto, with Okta in development and CVS Health using it to connect internal MCP servers.

## Practical use

Enterprise security teams can use the standard to design revocable, per-agent access controls for agents, and developers of MCP servers and agent platforms can implement WAG support based on the IETF draft and protocol extension documentation.

## Evidence and limitations

The content is an official announcement with support status reported at the time: Claude Tag is in public beta and Claude Managed Agents in private beta. Enterprise cases such as CVS Health are vendor-reported, and the standard is still at the IETF draft stage.

[Source](https://claude.com/resources/articles/workload-authorization-grant)
