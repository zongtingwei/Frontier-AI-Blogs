# Claude API adds mid-conversation effort and system message controls for long conversations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-01

The post describes three beta features for the Claude platform: a system message containing output_config.effort lets you change the effort for subsequent turns mid-conversation while preserving prompt caching; setting clear_at to next_user_message makes a system message render only for the current turn, then remain in history without counting toward token cost; and setting thinking.display to updates shows short progress notes Claude writes between tool calls. The corresponding beta headers are mid-conversation-output-config-2026-07-01, mid-conversation-system-clear-at-2026-08-21, and thinking-display-updates-2026-08-18.

## Practical use

When building long-conversation or agent applications, you can adjust effort per turn, inject system instructions that apply to a single turn, and show end users work progress while controlling token cost and caching.

## Evidence and limitations

All three features are in beta and enabled via beta headers. Per-message effort was at the time only supported for Claude Fable 5.1, Claude Mythos 5.1, and Claude Opus 5 on the Claude API.

[Source](https://claude.com/changelog/mid-conversation-effort-and-system-context)
