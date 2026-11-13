# Managing context on the Claude Developer Platform

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

The article introduces context editing and the memory tool, then in public beta: the former clears stale tool calls and results as token limits approach, while the latter persists cross-session information via files on developer infrastructure. Both, combined with Claude Sonnet 4.5's context awareness, help retain project state, research findings, and intermediate results. On an internal agent search benchmark, the vendor reports 39% performance improvement when used together and 29% with context editing alone; a 100-turn web search evaluation showed 84% token savings.

## Practical use

Helps developers distinguish in-window cleanup from out-of-window persistence and design state retention, result eviction, and client-side storage responsibilities for long tasks.

## Evidence and limitations

The improvement figures come from vendor-specific benchmarks without details on metric definitions, sample size, or baseline configuration; they cannot be generalized to all long tasks and do not guarantee information is never lost.

[Source](https://claude.com/resources/articles/context-management)
