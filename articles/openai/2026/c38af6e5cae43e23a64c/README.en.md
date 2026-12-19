# A practical guide to the GPT-6 model family: selection, prompting, and long-task management

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-02

The post introduces three GPT-6 models and their pricing: GPT-6Astra ($10 input / $50 output) for the hardest reasoning, GPT-6.1Sol ($2/$10) offering near-Astra intelligence at roughly a fifth of the price, and GPT-6Luna ($0.10/$0.50) for scaled everyday tasks. It gives production advice: use prompt caching (up to 95% savings on cached input) and compaction to manage context and cost, choose models, reasoning effort, and speed modes per task, and rewrite prompts and AGENTS.md with clear task descriptions, decision boundaries, and completion criteria. For long tasks spanning hours or days, the API supports mid-turn steering, async tool calls, and multi-agent delegation (beta); Codex can answer clarifying questions mid-work and be redirected anytime, and computer use can operate web and desktop apps lacking APIs.

## Practical use

Helps developers pick the right GPT-6 model and reasoning tier per workload, apply caching, compaction, steering, and async tools to cut cost and latency, and set up monitoring and data controls from prototyping through production.

## Evidence and limitations

The content reflects OpenAI's official guidance and pricing at publication time; multi-agent delegation was beta and Ultrafast applied only to GPT-6 Astra. Cache discounts vary by model, so actual task success rates, latency, and cost should be tested per workload.

[Source](https://openai.com/index/practical-guide-building-gpt-6)
