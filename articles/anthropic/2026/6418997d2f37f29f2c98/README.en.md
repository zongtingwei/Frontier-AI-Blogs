# Claude models explained: choosing the best model for your use case

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

The article introduces the Mythos/Fable, Opus, Sonnet, and Haiku models by capability, speed, and cost, and recommends generally starting with the most intelligent generally available model to establish a quality baseline, then adjusting reasoning effort or testing smaller models. Model selection should consider task difficulty, latency, access restrictions, and per-task cost rather than comparing token prices alone. It also describes a consultant strategy where a cheap execution model consults a stronger model on demand, and stresses using custom evaluations on real production tasks as the final arbiter.

## Practical use

Provides a selection workflow from quality baseline to cost optimization, useful for designing model routing experiments, comparing reasoning-effort settings, and evaluating multi-model collaboration.

## Evidence and limitations

This is vendor selection guidance; lower per-task cost with larger models is not universally guaranteed. Quantified examples of the consultant strategy are limited to the stated SWE-bench Pro configuration and cannot be directly extrapolated to other workloads.

[Source](https://claude.com/resources/articles/claude-models-explained-choosing-the-best-model-for-your-use-case)
