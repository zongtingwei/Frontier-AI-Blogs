# What is Model Context Protocol? Connect AI to your world

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-31

This blog introduces Model Context Protocol (MCP), an open standard defining how LLMs communicate with external systems, likened to a universal interface like USB-C. MCP was designed by Anthropic's David Soria Parra and Justin Spahr-Summers, based on the Language Server Protocol, and open-sourced in November 2024. It uses a client-server bidirectional architecture where AI applications implement MCP Clients and applications/databases provide MCP Servers, eliminating the need for custom integrations per app; the post lists examples of Connectors in Claude such as Canva, Notion, Linear, Figma, Stripe, and Sentry.

## Practical use

Readers can quickly understand MCP's positioning, how it works, and who it suits; developers can learn how to build custom MCP Servers in TypeScript or Python, while general users can learn how to configure Connectors in Claude to link common tools.

## Evidence and limitations

This is an official Anthropic introduction page focused on concepts and ecosystem description, with no technical specification details or performance benchmarks. The listed Connectors and ecosystem descriptions reflect the state at publication time; actual available integrations should be checked against official documentation.

[Source](https://claude.com/resources/articles/what-is-model-context-protocol)
