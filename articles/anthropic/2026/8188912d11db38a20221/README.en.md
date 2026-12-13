# Centrally manage authorization for MCP connectors

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

Claude introduces Enterprise-managed authorization, letting admins authorize MCP connectors once through an identity provider (Okta at launch), so employees automatically get connector access on first sign-in without individual OAuth grants. Access inherits from IdP groups and roles, applies consistently across Claude chat, Claude Code, and Cowork, and supports shortened token lifetimes and restricting connectors to IdP connections to separate work from personal accounts. Launch connectors include Asana, Atlassian, Canva, Figma, Granola, Linear, and Supabase, alongside an open Enterprise-Managed Authorization extension for MCP; HubSpot, Ramp, and Webflow are deploying it.

## Practical use

Helps enterprise IT and security teams fold MCP connector authorization and revocation into existing identity workflows for zero-effort onboarding, and gives developers an open extension to implement the same standard for their own connectors or identity providers.

## Evidence and limitations

The post states the feature is generally available with added Datadog, Notion, and Slack support, but also describes it as beta for Team and Enterprise plans requiring access requests, so availability status should be read per both statements in the original; Okta is the only launch IdP, and customer quotes are vendor-reported and not independently verified.

[Source](https://claude.com/resources/articles/enterprise-managed-auth)
