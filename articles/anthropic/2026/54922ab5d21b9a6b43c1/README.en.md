# Choosing a Claude model and effort level in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-07

The official article explains the difference between two Claude Code settings: model selection determines which frozen set of trained weights is used and the per-token cost, while effort level is an input sent with each request that controls how many files Claude reads, how much verification it does, and how deeply it advances multi-step tasks—not just thinking time. It offers guidance: use the model's default effort for most tasks, smaller models for routine tasks and larger models for hard or ambiguous tasks; on errors, first check the context, then decide whether the model lacks capability (switch to a larger model) or the effort was insufficient (raise effort). It notes Opus 4.8 at default effort produced better results with similar token counts, and Fable completes long multi-step work other models cannot match but has the highest per-token cost.

## Practical use

Helps Claude Code users understand tokenization, weights, and inference, and how to choose model and effort by task type and failure mode, trading off speed, cost, and quality.

## Evidence and limitations

Capability and cost comparisons and the Opus 4.8 and Fable performance claims come from the blog author's internal testing and official reports—empirical guidance, not guarantees; the post reflects product state at publication time. Effort does not hard-cap token consumption; the only hard limit is max_tokens.

[Source](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)
