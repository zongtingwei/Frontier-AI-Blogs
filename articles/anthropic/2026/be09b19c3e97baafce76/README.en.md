# Claude Code Compacts Long Conversations Left Idle

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

The changelog describes automatic compaction for long terminal conversations. After about 54 minutes idle, a conversation containing at least 200K tokens is compacted just before the one-hour prompt cache expires, so the next message does not need to reprocess the entire conversation. A line beginning with "Compacted while idle" appears. CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS changes the 200K-token minimum, while "idleCompaction": false in settings.json disables the behavior. Either option requires Claude Code 2.1.290 or later.

## Practical use

Users can reduce repeated processing when returning to long sessions and can tune the token threshold or turn off automatic compaction.

## Evidence and limitations

The behavior applies only when the idle-time and token conditions are met, and configuration requires version 2.1.290 or later. The post provides no measurements of information preservation or actual cost changes after compaction.

[Source](https://claude.com/changelog/claude-code-idle-compaction)
