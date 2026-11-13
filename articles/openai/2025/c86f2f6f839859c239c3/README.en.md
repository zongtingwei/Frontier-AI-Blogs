# Why we built the Responses API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-22

The Responses API extends the chat interface into a reasoning-and-action loop, supporting multi-turn agent tasks by persisting reasoning state, emitting multiple ordered output events, and providing hosted tools. OpenAI reports GPT-5 via this API scored 5% higher on TAUBench than via Chat Completions, with cache hit rates improving 40–80% in internal tests. Reasoning state persists hidden and encrypted; clients get tool-call outputs but not raw chain-of-thought.

## Practical use

Useful for developers weighing state persistence, tool orchestration, and structured output trade-offs when choosing agent interfaces and designing debug logging.

## Evidence and limitations

Performance figures come from the vendor's own tests without full evaluation configurations, so cost or latency gains cannot be extrapolated to arbitrary applications; Chat Completions remained supported at the time.

[Source](https://developers.openai.com/blog/responses-api)
