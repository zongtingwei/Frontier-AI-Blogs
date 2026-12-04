# Customer-Managed Encryption Keys for Claude Enterprise

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-15

The changelog says eligible Claude Enterprise organizations could then encrypt certain new Claude data at rest, including chats, projects, and files, with a key in their own cloud account instead of an Anthropic-managed key. The key could be revoked, with coverage explained in the CMEK documentation; CMEK was generally available on claude.ai and in Claude Code in the terminal, and access required contacting the Anthropic account team. After Anthropic enabled CMEK, an Owner or Primary Owner connected a key, and only content stored afterward was encrypted with it.

## Practical use

This supports evaluation of customer-held keys, revocation, and the deployment process for encryption at rest.

## Evidence and limitations

It applied only to eligible organizations and certain new data, encrypting content stored only after enablement and key connection; the effects and coverage of revocation require the CMEK documentation.

[Source](https://claude.com/changelog/customer-managed-keys-claude-enterprise)
