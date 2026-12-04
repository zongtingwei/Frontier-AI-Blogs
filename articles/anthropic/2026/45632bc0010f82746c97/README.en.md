# Customer-Managed Encryption Keys on the Claude Platform

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-01

The post explains that Claude Platform organizations can encrypt certain data at rest using their own keys in AWS KMS or Google Cloud KMS. They can rotate and revoke keys and log key operations in their KMS; CMEK covers the Claude API and Claude Console, and admins attach keys to individual workspaces through the Console or Admin API after obtaining access.

## Practical use

Organizations can manage key lifecycles and operation logs in supported workspaces and deploy CMEK workspace by workspace.

## Evidence and limitations

Coverage is limited to certain at-rest data and the two named KMS services, and access requires contacting the Anthropic account team. Revocation effects are defined in the CMEK documentation, while workspaces without a key are unaffected.

[Source](https://claude.com/changelog/customer-managed-keys-claude-platform)
