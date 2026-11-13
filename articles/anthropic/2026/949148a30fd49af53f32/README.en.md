# Agent identity in Claude Tag: a new access model for autonomous, team-wide AI

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-24

Claude Tag's agent identity gives Claude in shared channels an admin-configured standalone account, with permissions determined by workspace baselines and channel configuration rather than the requesting user's own permissions. Private channels get distinct identities while public channels share a workspace identity, and channel members may access resources via Claude that they lack direct permissions for. The article also covers credential injection, network allowlists, and audit mechanisms; direct messages use personal accounts, while just-in-time authorization and user-permission overlay checks are future plans.

## Practical use

Helps administrators understand the relationship between channel membership and agent resource permissions, and configure access scope, isolate sensitive channels, and review operation logs accordingly.

## Evidence and limitations

This is an official architecture description without independent security validation; channel permissions are not the requester's permissions, and user-level overlay checks were planned, not existing protections.

[Source](https://claude.com/resources/articles/agent-identity-access-model)
