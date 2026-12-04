# MCP Tools Can Start Background Tasks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

The blog says that with a connector supporting tasks, an MCP tool call can start a long-running background task in new chats in the unified Claude experience and in Claude Code on the web, with Claude picking up the result when ready. At the time, background tasks were generally available on Pro, Max, and Ultra plans and rolling out to Team and Enterprise organizations.

## Practical use

It allows time-consuming operations to run in the background without blocking the current interaction while waiting, then delivers the result on completion.

## Evidence and limitations

The connector must support tasks. At the time, the feature did not work in some places, including project threads, incognito chats, and Claude Code cloud scheduled tasks, and rollout to Team and Enterprise was still in progress.

[Source](https://claude.com/changelog/background-mcp-tasks-come-to-claude-code-on-the-web)
