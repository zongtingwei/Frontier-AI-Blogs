# Maximizing the value of your Claude Code sessions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-14

The blog explains Claude Code session cost drivers: token pricing depends on model, input/output type, and prompt cache hits, with output tokens about 5x input price and cache reads 0.1x. Session cost depends on tokens entering context, number of turns, and parallel contexts. Recommended practices: run /clear between tasks, avoid switching /model or /effort mid-session (which breaks the cached prefix), use @-mentions to attach files instead of Read calls, silence noisy commands or delegate them to subagents, run /context in a new session to check preloaded content, and /compact before leaving while cache is still valid.

## Practical use

Directly actionable steps to reduce Claude Code usage and subscription limit consumption. Also clarifies that /rewind beats /compact, cache expiry (1 hour for subscriptions, 5 minutes API default), command outputs over 30000 characters are written to files, MAX_THINKING_TOKENS=0 disables thinking, and /autocompact 200k restores auto-compaction.

## Evidence and limitations

Based on Claude Code pricing and caching as described at publication; cache durations and version-specific features (like /autocompact in v2.1.221+) may change. The price multipliers (5x, 0.1x, 2x) are official figures, but actual billing follows current official pricing.

[Source](https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions)
