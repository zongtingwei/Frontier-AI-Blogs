# Introducing the Model Context Protocol

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-25

Anthropic announced the open-source Model Context Protocol (MCP), a unified protocol connecting AI assistants to content repositories, business tools, and development environments to reduce per-source custom integrations. Its architecture consists of servers exposing data and clients connecting to them; at launch it shipped with a specification, SDKs, local server support in Claude Desktop, and prebuilt connectors. Early adopters are profiled, with remote production deployment tooling listed as future work.

## Practical use

Helps developers understand the client-server division of MCP and provides an architectural reference for enterprise data access, connector reuse, and tool integration.

## Evidence and limitations

As a launch announcement, it offers no quantitative measures of interoperability, reliability, or security; preserving context across tools is an ecosystem vision, and remote deployment support was not complete at launch.

[Source](https://www.anthropic.com/news/model-context-protocol)
