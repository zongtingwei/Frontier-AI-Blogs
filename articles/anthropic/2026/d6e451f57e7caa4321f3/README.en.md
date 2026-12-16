# MCP Event Subscriptions Enter Beta in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

The blog states that Claude Code could subscribe to Model Context Protocol (MCP) servers offering events and act when an event, such as a completed build, arrived. This was an opt-in beta for Pro, Max, and Ultra plans, requiring Claude Code v2.1.345 or later in a local terminal with CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1 set.

## Practical use

It enables experiments with local workflows in which external events trigger follow-up actions by Claude, and gives the exact version, plan, and environment-variable requirements for activation.

## Evidence and limitations

It applies only to MCP servers that offer events and, at the time, required an eligible paid plan and a local terminal. The beta could change based on feedback; no stability, compatibility, or effectiveness evaluation is reported.

[Source](https://claude.com/changelog/mcp-event-subscriptions-in-claude-code)
