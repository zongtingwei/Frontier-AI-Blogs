---
article_id: 8f555fe918e1ef562b9b
source_content_hash: cea07e212c6447b1deff71d2929c2ead6687982cb30c0b5baf253f5d3e22abde
source_summary_hash: 43dc0b7afa65893676175d97ef81b91b290202d436278a4639fbffe3e340661f
generated_at: '2026-11-13T10:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On a WebSocket connection, the server keeps a connection-scoped, in-memory
  cache of previous response state.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 6d4a90eef2df0020cf28127732fd51a30e38707845ca034c05358001882175ec
---

# Speeding up agentic workflows with WebSockets in the Responses API

The article explains that as model inference got faster, API overhead became a more visible bottleneck in multi-turn agent calls. OpenAI addresses this via caching, fewer network hops, and persistent WebSocket connections that reuse session state so later requests process only new information, while keeping the familiar request structure; the company and early customers report improvements up to about 40% for some workflows, and it describes GPT-5.3-Codex-Spark reaching a 1,000 tokens-per-second target in production.

## Practical use

Helps agent developers with frequent tool calls understand latency sources and adopt optimization ideas like connection-scoped caching, incremental processing, and asynchronous post-processing.

## Evidence and limitations

The article mixes different metrics — time to first token, inference throughput, and end-to-end latency. Gains come from multiple optimizations and specific customer workloads, so the top improvement figures or peak throughput should not be treated as general guarantees.

[Source](https://openai.com/index/speeding-up-agentic-workflows-with-websockets)
