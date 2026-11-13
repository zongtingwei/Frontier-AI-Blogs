# Secure access to the Claude Platform with Workload Identity Federation

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-17

The article announces general availability of Workload Identity Federation (WIF) on the Claude Platform at the time, supporting OIDC-compliant identity providers across all Claude API endpoints. The platform binds external identities to service accounts via federation rules, verifies token claims, and issues short-lived access tokens constrained by account roles, with audit trails of exchanges and requests. Configuration is available via the console or Admin API, and static API keys can coexist with WIF to enable workload-by-workload migration.

## Practical use

Useful for planning passwordless authentication for CI, cloud services, and Kubernetes workloads, and understanding how external identities, service accounts, least privilege, and auditing relate.

## Evidence and limitations

It is a feature release note without token lifetime details, concrete configuration guidance, or security test results. OIDC compatibility does not substitute for correctly configuring federation rules and permission scopes.

[Source](https://claude.com/resources/articles/workload-identity-federation)
