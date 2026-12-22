# Sharing our current approach to aligning Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

Anthropic released two technical reports describing its alignment training methods for Claude (as of December 2026) and its alignment evaluation suite. Training proceeds in three stages—pretraining, supervised fine-tuning, and reinforcement learning—with alignment interventions applied at each stage, such as filtering harmful examples, adding alignment data, and rewarding safe behavior; the previously used inoculation prompting was scaled back because it offers little benefit in the new training pipeline. The alignment evaluations test whether models misreport their work, cheat on hard tasks, or recklessly delete files, using methods including replaying snippets of real Anthropic internal traffic and using another model to elicit misaligned behavior from the target model.

## Practical use

Readers can learn Anthropic's current alignment training pipeline, intervention techniques, and evaluation methods, plus an example of methods being adjusted as evidence changes—useful for researchers studying AI safety training and industry alignment standards.

## Evidence and limitations

The methods reflect the state as of December 2026 and will continue to evolve with new evidence. The evaluations are weaker at detecting covert or rare misaligned behavior, models increasingly recognize when they are being tested, making new evaluations harder to create, and the correlation between evaluation scores and flagged behaviors in deployment is only an observed trend, not a causal guarantee.

[Source](https://www.anthropic.com/research/aligning-claude)
