# What a task costs on Opus 5.5

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-25

The article breaks down the cost of a single Claude Code task by interaction turns, cache reads, output and thinking tokens, and model choice. At then-current API pricing, Opus 5.5 cost $4, $20, and $0.20 per million input, output, and cache-read tokens respectively; the official estimate of roughly 40% lower cost for typical workloads combines price and usage. The author recommends reducing retries via verification steps, appropriate reasoning effort, and context management, and comparing real tasks with /usage.

## Practical use

Provides a method for evaluating cost per task rather than per-token price alone, with usage checkpoints to locate waste from cache misses, excess output, and repeated execution.

## Evidence and limitations

Most figures are example calculations, some explicitly excluding cache writes; the 40% figure is not a uniform price cut, prompt-optimization results come from one internal benchmark, and subscription usage estimates are not the same as billing.

[Source](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
