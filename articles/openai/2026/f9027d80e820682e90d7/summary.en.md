---
article_id: f9027d80e820682e90d7
source_content_hash: e4fa9797c0560b5d59a5adab99eafa94c1b5851d97ec471ea0225a2ea89a7188
source_summary_hash: ca68bbd920d7fd11dbc8e5d88dc49b7fe2021450e3b4702f9709c9cfb9e36524
generated_at: '2026-11-13T10:45:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We now give cache discounts for eligible shared prefixes reused within
  a 30-minute window.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: f4cd4f800b3bac40ccebbc9ce537a3c6b52f4296af5fb5d170ef46a437ba11f3
---

# Better prompt caching for GPT-6

The article covers prompt-caching updates for the GPT-6 family at the time: cache discounts for eligible shared prefixes reused within a 30-minute window, plus new cache-hit dashboards, miss diagnostics, and explicit cache breakpoints. For continuously running agents, it recommends stabilizing tool definitions and ordering, appending instructions, and using configuration_update to adjust reasoning effort without changing request-level settings. Cache warming can pre-process known context, moving some computation out of user wait time.

## Practical use

Provides concrete checkpoints for optimizing input cost and latency in multi-turn agents, from monitoring hit rates and locating tool/input changes to adjusting context organization.

## Evidence and limitations

The mechanisms described apply to the GPT-6 family at that time and should not be extrapolated to other models or current services; the up-to-90% discount applies to cached input tokens and does not mean total costs fall by the same amount, with no measured gains per workload given.

[Source](https://openai.com/index/better-prompt-caching-for-gpt-6)
