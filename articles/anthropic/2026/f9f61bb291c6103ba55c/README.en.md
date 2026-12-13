# Using Claude Code: Session Management and 1M Context

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-15

The article explains how Claude Code's context window, context rot, and compaction work, and presents five branching options: continue, /rewind, /clear for a new session, /compact, and subagents. Practical tips include starting a new session for new tasks, using rewind instead of corrective retries, and using subagents to isolate tasks that only produce intermediate noise, along with a decision table matching situations to tools.

## Practical use

Directly applicable to optimizing daily Claude Code session management: knowing when to compact, clear, or spawn a subagent reduces quality loss from context rot and bad compactions, and the /usage command shows consumption.

## Evidence and limitations

Based on the Anthropic team's experience with Claude Code's 1M context version and customer feedback; it is official practice advice with no quantitative benchmark data, and results vary by task type and usage style.

[Source](https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context)
