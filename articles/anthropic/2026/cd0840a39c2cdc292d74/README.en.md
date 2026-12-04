# Network Secrets for Claude Code Cloud Environments

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The changelog says users can store an API key or token as a network secret in an Anthropic-hosted Claude Code cloud environment, allowing Claude to call the API from a session without seeing the key. After a request leaves the session's virtual machine, Anthropic's agent proxy adds the key only for requests to listed hosts, keeping it outside the VM. Environment variables remain available and readable by environment users. The feature was generally available on Pro, Max, Ultra, and Team plans, while Enterprise Owners could add secrets.

## Practical use

This provides an additional way to configure third-party API access for cloud coding sessions without placing the key inside the VM, alongside existing environment-variable workflows.

## Evidence and limitations

The proxy adds keys only for requests to listed hosts. Availability was limited to supported hosted environments, plans, and administrative roles, and the feature did not remove the need to control access to environment variables.

[Source](https://claude.com/changelog/network-secrets-for-claude-code)
