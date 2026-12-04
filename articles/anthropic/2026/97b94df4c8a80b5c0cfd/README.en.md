# You can now create personal and service account keys in the Console

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-27

The Claude Console added personal and service account keys. Both key types run with the identity and permissions of their associated account, stop working automatically when the user leaves the organization or the service account is archived, and make it easier for admins to track usage by account. Keys can be scoped to a single workspace, or used on admin endpoints across all workspaces the account can access.

## Practical use

Helps developers and admins understand the permission mechanics and invalidation rules of the new key types, choose appropriate keys for personal versus service account use, and audit usage by account.

## Evidence and limitations

This is only a brief update announcement. Workspace API keys remain supported as a legacy option, and no details on quotas, billing, or security policies are provided.

[Source](https://claude.com/changelog/console-personal-and-service-account-keys)
