# Introducing Claude Sonnet 4.6

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-17

Anthropic has released Claude Sonnet 4.6, which the company says improves across coding, computer use, long-context reasoning, agentic planning, knowledge work, and design, and offers a beta 1M-token context window. In early Claude Code testing, users preferred Sonnet 4.6 over Sonnet 4.5 in roughly 70% of cases and over Opus 4.5 in roughly 59%, with reported improvements including less over-engineering, fewer false claims of success, and fewer hallucinations. The model shows steady gains over its predecessor on the OSWorld computer-use benchmark, significantly improved prompt-injection resistance compared to Sonnet 4.5, and pricing unchanged from Sonnet 4.5 ($3/$15 per million tokens starting).

## Practical use

Developers can use the official benchmarks and user preference data to decide whether to migrate applications from Sonnet 4.5 to Sonnet 4.6; teams handling very long context such as entire codebases or lengthy contracts can look at the 1M context window and compaction feature; users automating older software without APIs can evaluate its computer-use capability; free and Pro users can access it directly on claude.ai and other platforms.

## Evidence and limitations

Performance figures come mainly from Anthropic's self-reported benchmarks, early user preference tests, and third-party benchmarks like OSWorld, and the model still trails the most skilled humans at computer use. Vending-Bench Arena is a simulated business environment evaluation and does not reflect real operating results; the 1M context and compaction are beta features.

[Source](https://www.anthropic.com/news/claude-sonnet-4-6)
