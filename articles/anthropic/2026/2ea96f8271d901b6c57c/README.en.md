# Claude Tag Supports Personal Connectors in Channels

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-24

Claude Tag (beta) could use a requester's own connectors, such as their calendar, drive, or CRM accounts, for requests made in a Slack channel, and nobody else could use them. It asked the requester the first time a connector was needed and then used it in the thread; rollout began on Team plans, with Enterprise to follow.

## Practical use

This lets channel requests draw on the requester's work data while giving teams a choice of response-review controls.

## Evidence and limitations

Users could review each response before posting or use auto mode, which held responses flagged by its sensitive-content check for review. Anything Claude posted was visible to everyone in the channel, and scheduled routines continued using connectors attached to the channel by an admin.

[Source](https://claude.com/changelog/claude-tag-personal-connectors)
