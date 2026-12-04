# Claude Apps Gateway Provides a Self-Hosted Control Plane for Claude Code Cloud Deployments

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-29

The blog introduced the Claude apps gateway as a self-hosted control plane for running Claude Code on Amazon Bedrock, Google Cloud, or Microsoft Foundry. It provided corporate SSO login, centrally enforced policy, role-based access, and per-user cost attribution. It replaced a cloud credential for every developer, settings pushed to every laptop, and separate spending-visibility tooling. The gateway ran as a single stateless Linux container backed by PostgreSQL; onboarding and offboarding consisted of adding or removing developers in the identity provider.

## Practical use

It supports centralized identity, access, policy, and cost-attribution management for multi-cloud Claude Code deployments while simplifying developer onboarding and offboarding.

## Evidence and limitations

Organizations had to operate the Linux container and PostgreSQL themselves, and only three cloud platforms were listed. The blog provided no independent validation of security, reliability, or cost savings.

[Source](https://claude.com/changelog/claude-apps-gateway)
