# How Anthropic runs large-scale code migrations with Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-16

Anthropic describes how, within about a month, it used Claude Fable 5, Claude Opus 4.8, and dynamic workflows to migrate 10 code packages. Two cases: Bun co-founder Jarred Sumner migrated roughly a million lines of Zig to Rust in under two weeks, with 100% of tests passing before merge and 19 regressions after merge that were fixed; Mike Krieger migrated Python to 165,000 lines of TypeScript over a weekend, cutting compile time from about 8 minutes per platform to about 2 seconds. The post outlines a six-step process—build a judge, write a rulebook, stress-test the rules, batch-translate, compile, run tests, and align behavior—with the core idea of fixing the process loop that generates code rather than fixing code one defect at a time.

## Practical use

Offers directly reusable practices for multi-agent migration: mechanically recoverable work queues, adversarial review, fixing rules by root cause instead of per-file patches, and using large models for review with small models for batch implementation to control token cost. The Bun case also provides a cost reference: about 5.9 billion input tokens and 690 million output tokens, roughly $165,000 at API pricing.

## Evidence and limitations

The data comes from two self-reported success cases in an official Anthropic blog post and has not been independently verified. Bun migration results such as memory dropping from 6,745 MB to 609 MB and a 19% smaller binary are officially reported benchmarks, and the migration still involves trade-offs (about 4% of the Rust code sits in unsafe blocks); the models and timelines reflect the situation at the time.

[Source](https://claude.com/resources/articles/ai-code-migration)
