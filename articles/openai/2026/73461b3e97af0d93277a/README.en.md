# Introducing GPT-6 Sol and Luna

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-22

OpenAI's blog introduces GPT-6 Sol and GPT-6 Luna, two new models trained with methods similar to GPT-6 Astra and focused on cost efficiency, with API prices 50% lower than the corresponding GPT-5.6 models. Officially reported results: Sol scores 33.2% on AutomationBench at roughly 9% of Claude Opus 5's cost, and 68.8% on DeepSWE v1.1, close to Claude Fable 5's 69.9% with about 80% lower per-task cost. The post also covers prompt caching improvements (90% discount on cached reads), a factual error rate about half that of the previous generation, and how Sol/Luna are available in ChatGPT Work, Codex, and the API.

## Practical use

Useful for understanding Sol/Luna's positioning, pricing, and benchmark results at the time, plus concrete API prompt-caching tools and configuration options (cache diagnostics tool, explicit breakpoints, and adjusting reasoning effort without breaking the cache).

## Evidence and limitations

All benchmark figures are OpenAI self-reported, with some competitor scores taken from public reports under differing methodologies (e.g., Claude Fable 5.1's cost excludes Opus 5 fallback costs on roughly 40% of tasks). Factuality evaluation is based on user-flagged errors from atypical conversations, alignment tests use deliberately difficult scenarios that don't reflect typical failure rates, and evaluation conditions may differ from production ChatGPT.

[Source](https://openai.com/index/introducing-gpt-6-sol-and-luna)
