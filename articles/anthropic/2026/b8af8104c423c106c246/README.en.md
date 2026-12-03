# Introducing Claude Opus 4.7

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-16

Anthropic announced Claude Opus 4.7, which improves over Opus 4.6 in complex software engineering, instruction following, high-resolution images (up to 2,576 pixels on the long edge), and filesystem memory, with leading results on the Finance Agent and GDPval-AA benchmarks. Pricing is unchanged at $5 per million input tokens and $25 per million output tokens, but a new tokenizer may consume about 1.0–1.35x more tokens for the same input, and output increases at high effort. The release also adds an xhigh effort tier, an API task budget public beta, /ultrareview and auto mode in Claude Code, and safeguards that automatically detect and block high-risk cybersecurity uses.

## Practical use

Readers can assess token-cost changes and migration considerations before upgrading or choosing a model; developers can use the effort tiers, task budgets, and migration guide to adjust prompts and tooling, and should retune prompts that relied on the older model's more lenient interpretation, given the more literal instruction following.

## Evidence and limitations

Benchmark results, internal testing, and early user feedback are Anthropic self-reported, and the company recommends measuring differences with real traffic; the cybersecurity capability comparison with Mythos Preview is stated without specific evaluation numbers.

[Source](https://www.anthropic.com/news/claude-opus-4-7)
