# Lessons from building Claude Code: Prompt caching is everything

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-30

The article summarizes how Claude Code designs agents around prefix-matching caches: static system prompts and tools first, project and session content next, dynamic messages last, avoiding timestamps or tool ordering/definition changes that break the cache. The team passes state by appending messages, keeps tool definitions stable with lazy-loaded full descriptions, and lets compaction requests reuse the parent session prefix to reduce recomputation, while stressing monitoring of cache hit rates, reserving compaction headroom, and noting caches cannot be reused across models.

## Practical use

Useful for debugging cost and latency issues in long-session agents, with directly actionable patterns for prompt ordering, tool management, model switching, and context compaction.

## Evidence and limitations

This is engineering experience from Claude Code and related APIs, without cost or latency comparisons under unified test conditions. Whether switching models is more expensive depends on existing context and cache state, so the examples should not be generalized.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything)
