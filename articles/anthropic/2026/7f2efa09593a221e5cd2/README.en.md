# Workload identity authentication for the Claude API without static keys

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-04

The blog says workloads could authenticate to the Claude API using short-lived OIDC tokens from an existing identity provider, avoiding a long-lived API key that must be stored, rotated, or could leak. Supported providers and systems included AWS IAM, Google Cloud, GitHub Actions, Kubernetes, Microsoft Entra ID, Okta, and SPIFFE. WIF covered all Claude API endpoints, including access through SDKs and Claude Code. Users configure issuers and federation rules in the Claude Console, while SDKs handle token exchange and refresh.

## Practical use

It connects existing cloud or CI/CD identity systems to the API and reduces static-credential storage and rotation.

## Evidence and limitations

The source does not detail provider-specific configuration, token lifetimes, migration steps, or security evaluation results.

[Source](https://claude.com/changelog/workload-identity-federation)
