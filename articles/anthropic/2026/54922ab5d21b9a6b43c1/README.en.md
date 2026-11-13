# Choosing a Claude model and effort level in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-07

The article distinguishes model choice from effort level in Claude Code: the former sets a fixed weight and capability range for handling requests, while the latter controls overall effort in reasoning, reading files, calling tools, and verification. The author recommends using the default effort in most cases, smaller models for routine tasks, and stronger models for complex or ambiguous tasks. On failure, check context first, then judge whether the issue is insufficient capability or a missed necessary step. Effort affects token consumption but is not a hard usage cap.

## Practical use

Offers actionable troubleshooting and cost-optimization guidance: add context when background is missing, raise effort when checks are skipped, and consider a stronger model after sufficient attempts still fail.

## Evidence and limitations

It is an official usage guide; quality and cost conclusions across models depend on the task and internal testing. No full evaluation methodology is provided, so raising effort or switching models is not guaranteed to improve results.

[Source](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)
