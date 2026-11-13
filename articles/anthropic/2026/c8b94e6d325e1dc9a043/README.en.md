# Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind.

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-24

Based on aggregated Claude Code usage data, the article notes developer sessions increasingly rely on long-running execution and heavy context, with per-request context growing 2.6x over six months. Anthropic estimates Opus 5.5 saves roughly 40% versus Opus 5 on typical token-billed workloads, due to lower input/output prices, lower cache-read prices, improved cache reuse, and fewer turns needed for some complex tasks; it recommends verifying gains via cache hit share and real task costs.

## Practical use

Provides a concrete decomposition method for coding-agent cost analysis: check token prices, cache hits, context size, and turns-to-task-completion separately.

## Evidence and limitations

The savings estimate is official, and Zeta Labs' results are a specific customer observation. Simple tasks may not need fewer turns, faster output does not mean fewer tokens, and the ~40% figure should not be applied to all codebases or subscription plans.

[Source](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)
