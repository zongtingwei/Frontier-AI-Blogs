---
article_id: 2d9b2aa26e18bdeea030
source_content_hash: 4dce2d103dfc0d3b4708c573f6f259e45d3240b6c6f2904f1febb795f8e2bc11
source_summary_hash: 235cd7b3205284e05660db8ebe5a0f94b5f71caf2857741c0340c67151197e72
generated_at: '2026-11-13T10:49:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Netomi instead designed for concurrency, taking advantage of low-latency
  streaming and tool-calling stability of GPT‑4.1.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:46+00:00'
  input_hash: 4a6412dd295e9b1255dcb1dfe46792f316d1c8842847d9c96109597fae456d8c
---

# Netomi's lessons for scaling agentic systems into the enterprise

The article describes how Netomi uses GPT-4.1 for low-latency tool calling and GPT-5.2 for complex planning, coordinating cross-system workflows in aviation, payments, and customer service through a governed execution layer. The architecture combines concurrent execution, tool parameter validation, policy checks, sensitive-data masking, and deterministic fallbacks. A company-reported enterprise case says that during high-traffic campaigns, with peaks above 40,000 concurrent customer requests per second, the system kept responses under three seconds and achieved 98% intent classification accuracy.

## Practical use

Provides a concrete reference for enterprise agent architecture: assign models by task, and build concurrency, observability, and fallbacks for uncertain situations into runtime design.

## Evidence and limitations

The performance figures are company self-reported, with no test methodology, latency distributions, or independent verification disclosed. Intent classification accuracy is not equivalent to end-to-end workflow completion and does not prove all business operations are safe and compliant.

[Source](https://openai.com/index/netomi)
