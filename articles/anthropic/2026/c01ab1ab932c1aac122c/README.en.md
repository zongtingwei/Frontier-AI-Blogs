# Auto Mode Becomes the Default in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

Starting August 14, new Claude Code sessions on Pro, Max, and Team run in auto mode. Users who pinned a default see no change, while those who selected another default themselves may receive a one-time prompt offering to switch. The auto mode classifier uses a small number of additional tokens per tool call, but as of August 7, users on those three plans were no longer charged for that overhead. Auto mode remains opt-in on Claude Enterprise, the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry. Enterprise administrators can make it the default through managed settings.

## Practical use

This clarifies the default mode for new sessions, whether existing preferences remain intact, how classifier overhead is billed, and how enablement differs across deployment channels.

## Evidence and limitations

The announcement gives no year, exact token overhead, or classifier performance results. The default change does not cover the listed Enterprise and cloud channels, and users with a pinned default are unaffected.

[Source](https://claude.com/changelog/claude-code-auto-mode-default)
