# Centrally manage authorization for MCP connectors

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

The article describes enterprises configuring MCP connectors centrally through their identity provider: after an admin authorizes a connector once, employees inherit access via existing groups and roles, can use it on first login, and get consistent access across Claude chat, Claude Code, and Cowork. Built on an open MCP extension, it supports centralized revocation, shortened token lifetimes, and enforced enterprise identity. An August update at the top of the article says the feature is generally available, with new support for Datadog, Notion, and Slack.

## Practical use

Provides a reference for planning connector onboarding, managing access through employee onboarding and offboarding, and integrating authorization for self-built MCP services.

## Evidence and limitations

The body still retains Team and Enterprise beta wording, which must be distinguished from the later update at the top. Identity providers and connectors must support the extension, and the security and efficiency claims lack independent verification.

[Source](https://claude.com/resources/articles/enterprise-managed-auth)
