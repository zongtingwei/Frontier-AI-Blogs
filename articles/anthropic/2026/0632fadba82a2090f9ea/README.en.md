# Enterprises Can Provision Connectors Through Their Identity Provider

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

The post announced that admins could provision MCP connectors for an entire organization through their identity provider, starting with Okta; a connector required authorization only once, after which teams gained access through existing IdP groups and roles and found it configured when first opening Claude. Admins could also require a connector to connect only through the IdP, keeping personal accounts out of work tools; enterprise-managed authorization was in beta on Team and Enterprise plans and required an access application.

## Practical use

Enterprises could deploy MCP connectors in bulk using existing IdP groups and roles, reducing per-member setup and optionally restricting authorization through personal accounts.

## Evidence and limitations

The beta required an application and initially named only Okta; no support timeline for other identity providers or evidence of effectiveness against real security incidents was provided.

[Source](https://claude.com/changelog/enterprise-managed-authorization-beta)
