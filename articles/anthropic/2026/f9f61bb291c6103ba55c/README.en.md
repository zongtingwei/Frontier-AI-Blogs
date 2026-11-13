# Using Claude Code: session management and 1M context

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-15

Centered on Claude Code's then-current 1M-token context window, the article explains performance degradation as context grows and why compaction summaries can lose information. It compares continuing sessions, rewinding, clearing, compacting, and subagents by task state: new tasks usually warrant a fresh session, wrong directions can be rewound and retried, long tasks can be compacted proactively with clear focus, and exploratory work needing only final conclusions can be delegated to subagents with independent contexts.

## Practical use

Offers a directly applicable session-decision framework for daily coding, helping preserve useful file information, reduce interference from failed attempts, and plan compaction and task handoffs.

## Evidence and limitations

The 1M context does not eliminate performance degradation and compaction still loses information; the advice comes mainly from official usage experience, with no quantified quality or cost comparison of the management options.

[Source](https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context)
