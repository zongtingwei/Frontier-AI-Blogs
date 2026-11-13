# Speeding up agentic workflows with WebSockets in the Responses API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

The article explains that as model inference got faster, API overhead became a more visible bottleneck in multi-turn agent calls. OpenAI addresses this via caching, fewer network hops, and persistent WebSocket connections that reuse session state so later requests process only new information, while keeping the familiar request structure; the company and early customers report improvements up to about 40% for some workflows, and it describes GPT-5.3-Codex-Spark reaching a 1,000 tokens-per-second target in production.

## Practical use

Helps agent developers with frequent tool calls understand latency sources and adopt optimization ideas like connection-scoped caching, incremental processing, and asynchronous post-processing.

## Evidence and limitations

The article mixes different metrics — time to first token, inference throughput, and end-to-end latency. Gains come from multiple optimizations and specific customer workloads, so the top improvement figures or peak throughput should not be treated as general guarantees.

[Source](https://openai.com/index/speeding-up-agentic-workflows-with-websockets)
