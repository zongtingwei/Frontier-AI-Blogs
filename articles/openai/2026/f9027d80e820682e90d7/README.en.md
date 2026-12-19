# Better prompt caching for GPT-6

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-22

OpenAI describes an improved prompt caching system for the GPT-6 series: eligible shared prefixes reused within a 30-minute window receive a cache discount of up to 90% on cached input tokens, with a higher default hit rate. New tools include a Prompt Caching Dashboard showing hit rates and cached/uncached token breakdowns, and diagnostics that identify cache_miss causes such as tools_changed along with affected token counts. Optimization techniques include explicit cache breakpoints, adjusting reasoning effort via configuration_update without breaking the cache, using allowed_tools and append-only developer messages to keep context reusable, and warming the cache at application startup to reduce latency.

## Practical use

Developers can monitor cache hits, diagnose misses, and design stable tool definitions and append-only instruction updates, reducing response times for long-running agent tasks and lowering cached input costs.

## Evidence and limitations

The discount and hit-rate claims are based on OpenAI's official description of the GPT-6 series, with the discount capped at 'up to 90%'; actual results depend on an application's prefix reuse, and each optimization should be validated against official guidance.

[Source](https://openai.com/index/better-prompt-caching-for-gpt-6)
