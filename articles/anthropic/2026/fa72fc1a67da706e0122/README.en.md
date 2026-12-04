# Claude Tag supports Slack Connect channels

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The blog explains that an Owner or Claude Tag admin could then allow Claude to respond in Slack Connect channels shared with another organization. The capability is off by default, and access bundles attached to a channel continue to apply after it becomes a Slack Connect channel. When a connector action requires approval, Claude posts a private Allow once / Deny card in the thread, while others only see that it is waiting. Claude also reads Slack's transcript of a voice clip when Slack provides one.

## Practical use

This enables Claude in cross-organization channels on demand while preserving access controls and handling connector actions through private approval cards.

## Evidence and limitations

Slack Connect support is off by default and must be enabled by an Owner or admin. Voice-content reading depends on Slack providing a transcript; the original does not explain behavior when none is available.

[Source](https://claude.com/changelog/claude-tag-slack-connect)
