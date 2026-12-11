# Workload Authorization Grant Available in Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

The post introduced Workload Authorization Grant (WAG), an open OAuth-based standard for giving each agent its own short-lived credential. This supports tracing individual agents across systems and cutting off one agent without replacing a shared key. To begin, users connect their OAuth authorization server in Claude Tag under Admin settings > Claude Tag > Federated agent access.

## Practical use

This is useful for deployments that need per-agent identity, cross-system auditing, and individual access revocation.

## Evidence and limitations

WAG was in public beta for Claude Tag and private beta for Claude Managed Agents, with access available by request.

[Source](https://claude.com/changelog/workload-authorization-grant-beta)
