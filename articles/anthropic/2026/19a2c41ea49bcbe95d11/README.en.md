# Maximizing the value of your Claude Code sessions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-14

The article explains Claude Code session costs through model selection, input and output billing, and prompt caching, noting that file and command outputs are repeatedly resent as historical context. It recommends choosing a model and reasoning effort at the start, using file references to reduce lookup calls, and controlling context size via quiet output, cleaning up irrelevant startup content, and clearing sessions between tasks. For long tasks and high-noise work, it discusses compacting and subagent isolation at the right moments, while warning that cache invalidation and repeated reads add cost.

## Practical use

Helps developers diagnose overhead by context size, retained turns, and parallel context count, and distinguishes when to use clearing, compacting, rewinding, or subagents.

## Evidence and limitations

Cache durations, price ratios, and command and version requirements reflect the product as described at the time of writing; the article includes no measured savings under unified tasks, and subagents may also increase cost through repeated reads.

[Source](https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions)
