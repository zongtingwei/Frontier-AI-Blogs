# Claude Tag API Manages Slack Settings from Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-23

The blog announced that the Claude Tag API allowed users to manage Claude Tag from their own systems, including enabling Claude channel by channel through an approval workflow, keeping configuration in version control, and auditing what applied in every Slack channel and where each setting came from. The `/v1/organizations/claude_tag/` endpoints were in beta for Claude Enterprise and required the `experimental-claude-tag-2026-10-21` header. A Primary Owner created an Admin API key in claude.ai with the `read:claude_tag` or `write:claude_tag` scope; the API was not available to Claude Console organizations at the time.

## Practical use

Teams could integrate Slack channel configuration into approval, version-control, and audit workflows and trace the source of each setting.

## Evidence and limitations

The endpoints were in beta and limited to Claude Enterprise, with no availability for Claude Console organizations. Key creation and read or write operations depended on owner status and the assigned scope.

[Source](https://claude.com/changelog/claude-tag-api)
