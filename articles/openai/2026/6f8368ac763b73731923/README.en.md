# The builder's guide to GPT-5.6

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-13

The blog presents the GPT-5.6 model family as delivering high agentic performance at lower cost: the smaller models Luna and Terra scored 84.04% on BrowseComp for $1.33, close to GPT-5.5 (Extra High)'s 84.36% at $33.27. The Responses API adds three capabilities: retained reasoning across calls with compaction for long conversations, native multi-agent orchestration, and programmatic tool calling (the model writes JavaScript to process tool outputs outside the context window). OpenAI reports that with retained reasoning and compaction enabled, GPT-5.6 Sol's ARC-AGI-3 score rose from 13.3% to 38.3% with roughly 6x fewer output tokens.

## Practical use

Offers developers concrete model-selection and architecture guidance for building agents: use smaller models like Terra/Luna with lower reasoning effort for high-throughput or latency-sensitive steps, and cut cost and latency via prompt caching (TTL of at least 30 minutes, cache breakpoints and prompt_cache_key), multi-agent parallelism, and programmatic tool calling.

## Evidence and limitations

The performance and cost figures are OpenAI's own benchmarks plus startups' self-reported production results, and reflect the models and API as of publication. The ARC-AGI-3 gain depends on a specific harness setup, so real-world benefits for other workloads need independent verification.

[Source](https://openai.com/index/builders-guide-to-gpt-5-6)
