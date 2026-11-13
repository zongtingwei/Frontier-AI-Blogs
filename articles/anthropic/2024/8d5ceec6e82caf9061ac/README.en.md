# Workspaces in the Anthropic API Console

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-10

The article describes Workspaces, then newly introduced in the Anthropic API Console, adding a management layer between an organization and individual API keys to separate development, staging, and production environments and different projects. Workspaces group keys, usage, and settings, assign user permissions, set monthly spend and rate limits, and allow per-workspace cost tracking; rate configurations for each workspace still fall under the organization's overall limits.

## Practical use

Provides a concrete design reference for budget allocation, permission management, and usage attribution in multi-project Claude deployments.

## Evidence and limitations

This is a historical feature description; it offers no permission matrix, limit-enforcement details, or deployment isolation strength, so a full security boundary cannot be inferred from it.

[Source](https://claude.com/resources/articles/workspaces)
