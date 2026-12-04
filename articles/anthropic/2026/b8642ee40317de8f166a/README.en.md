# Enterprise Admin Console Manages Claude Desktop on Third-Party Clouds

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-08

The post announced a beta allowing admins to manage Claude Desktop on third-party clouds from the Enterprise Admin Console without pushing an MDM profile or running a bootstrap server. Admins could configure the inference method, MCP servers, plugins, users, and role-based access. The console was optional, MDM profiles and bootstrap servers remained available, apps received settings when users signed in, and model requests continued to the organization's inference provider on Amazon Bedrock, Google Cloud, or Microsoft Foundry. Eligible organizations first had to ask their Anthropic representative to set up the deployment, then sign in at claude.ai/admin-settings.

## Practical use

It centralizes desktop configuration and access control for third-party-cloud deployments without eliminating existing MDM or bootstrap workflows.

## Evidence and limitations

The beta applied only to Claude Desktop on third-party clouds and required Anthropic to configure the organization for its deployment.

[Source](https://claude.com/changelog/desktop-enterprise-admin-console-beta)
