# Auto-delete idle sessions in Claude Desktop third-party (3P) deployments

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-10

Claude Desktop third-party (3P) deployments add a session retention feature: admins can set chatSessionRetentionDays, coworkSessionRetentionDays, or codeSessionRetentionDays so that idle chat, Cowork, and Code sessions are permanently deleted from users' devices, along with related files, after a specified number of days. Session types without a setting do not enable auto-deletion.

## Practical use

Admins can use this to configure local session data retention for third-party Claude Desktop deployments, reducing leftover session records and files on devices for data cleanup or compliance needs.

## Evidence and limitations

The feature applies only to third-party deployments where organizations configure their own inference provider, and does not cover other ways of using Claude Desktop; specific behavior details require consulting the official documentation.

[Source](https://claude.com/changelog/desktop-3p-session-retention)
