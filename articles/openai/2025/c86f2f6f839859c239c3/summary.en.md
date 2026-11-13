---
article_id: c86f2f6f839859c239c3
source_content_hash: 337c2c82a0cf412d99bb6b0b5071dbab709b2966c5561daba339cf99cc2ba507
source_summary_hash: 0845dd33b449cd7a7c32130ff9aa8ced5b180eecdfb498d201a7e99f005ec1ac
generated_at: '2026-11-13T10:49:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Responses can also emit multiple output items: not just what the model'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: c3463b14c218a17b354a9070903dd38f20e43ee32ed90dd91b311a107537d418
---

# Why we built the Responses API

The Responses API extends the chat interface into a reasoning-and-action loop, supporting multi-turn agent tasks by persisting reasoning state, emitting multiple ordered output events, and providing hosted tools. OpenAI reports GPT-5 via this API scored 5% higher on TAUBench than via Chat Completions, with cache hit rates improving 40–80% in internal tests. Reasoning state persists hidden and encrypted; clients get tool-call outputs but not raw chain-of-thought.

## Practical use

Useful for developers weighing state persistence, tool orchestration, and structured output trade-offs when choosing agent interfaces and designing debug logging.

## Evidence and limitations

Performance figures come from the vendor's own tests without full evaluation configurations, so cost or latency gains cannot be extrapolated to arbitrary applications; Chat Completions remained supported at the time.

[Source](https://developers.openai.com/blog/responses-api)
