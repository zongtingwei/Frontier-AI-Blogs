# Agent identity in Claude Tag: a new access model for autonomous, team-wide AI

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-24

This post describes Claude Tag's agent identity access model for multi-person collaboration: admins define a separate identity for Claude at the workspace level, permissions inherit per channel, and configurations like connectors, repository access, skills, and standing instructions can be overridden at the channel level. Private channels each get an independent identity, public channels share the workspace identity with memory and access respecting those boundaries, while DMs use the user's personal claude.ai account credentials. On security, credentials are stored separately with network egress allowlisting, and all routine tasks, memory writes, and network calls are audit-logged.

## Practical use

Helps admins understand how to shift permissions from per-user to per-channel, and how to start from a baseline configuration and gradually expand Claude's tool access based on audit records.

## Evidence and limitations

The content is official product description plus internal usage experience; the permission model details and future features (such as just-in-time credential granting) were plans at the time, and actual availability should be confirmed against official documentation.

[Source](https://claude.com/resources/articles/agent-identity-access-model)
