# Better prompt caching for GPT-6

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-22

The article covers prompt-caching updates for the GPT-6 family at the time: cache discounts for eligible shared prefixes reused within a 30-minute window, plus new cache-hit dashboards, miss diagnostics, and explicit cache breakpoints. For continuously running agents, it recommends stabilizing tool definitions and ordering, appending instructions, and using configuration_update to adjust reasoning effort without changing request-level settings. Cache warming can pre-process known context, moving some computation out of user wait time.

## Practical use

Provides concrete checkpoints for optimizing input cost and latency in multi-turn agents, from monitoring hit rates and locating tool/input changes to adjusting context organization.

## Evidence and limitations

The mechanisms described apply to the GPT-6 family at that time and should not be extrapolated to other models or current services; the up-to-90% discount applies to cached input tokens and does not mean total costs fall by the same amount, with no measured gains per workload given.

[Source](https://openai.com/index/better-prompt-caching-for-gpt-6)
