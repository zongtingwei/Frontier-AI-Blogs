---
article_id: bd68567228d606f30c64
source_content_hash: ada2dc018bed5832141e9bcfb64752cc0d26f445a3212d92755946573e7cfa5f
source_summary_hash: 2ac677da59b16b0f7729d9edff8bda0761c89d2bcd54e6847e2a405515f111ef
generated_at: '2026-11-13T10:50:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: With a single Responses API call, developers will be able to solve
  increasingly complex tasks
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: e38a0c11ebc1ddbad7b1c72b15ff3db17e7d61715d11b788729c0aca6438e801
---

# New tools for building agents: Responses API and Agents SDK

The article introduces the then-new Responses API, which integrates model calls with tools like web search, file search, and computer use, along with an open-source Agents SDK supporting handoffs, guardrails, and execution tracing. OpenAI reported SimpleQA scores for search models and multiple benchmark results for the computer-use model, while noting the latter remains unreliable on OS-level tasks. It also covers API migration plans, research-preview scope, and enterprise integration cases.

## Practical use

Provides a reference architecture for agent engineering, clarifying how models, tools, orchestration, tracing, and evaluation fit together and how to connect public web and internal documents.

## Evidence and limitations

Benchmark scores do not equal production reliability; the CUA's OSWorld success rate was only 38.1%, with human oversight recommended. Pricing, access tiers, and the Assistants API deprecation target were historical arrangements.

[Source](https://openai.com/index/new-tools-for-building-agents)
