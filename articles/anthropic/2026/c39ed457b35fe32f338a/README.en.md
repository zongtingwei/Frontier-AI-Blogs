# Approve 1Password Sign-Ins for Claude Browser Tasks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-16

The changelog states that Claude could use a user's 1Password logins during browser tasks so that work did not stall at a login screen. When Claude reached a login, 1Password showed the requested item, and the user could approve, swap, or deny it using biometrics. 1Password filled the login or one-time code outside Claude's view, and access ended when the task ended.

## Practical use

The integration reduces login interruptions while preserving item-by-item user authorization and limiting direct exposure of credentials to Claude. It was connected through Connectors in Settings.

## Evidence and limitations

This was a beta integration in Claude Desktop on macOS with Claude in Chrome, for Pro, Max, Team, and Enterprise plans. Required apps and extensions also had to be installed and configured, and an Owner or Primary Owner had to enable it first on Team and Enterprise plans.

[Source](https://claude.com/changelog/1password-for-claude)
