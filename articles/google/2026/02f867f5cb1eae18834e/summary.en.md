---
article_id: 02f867f5cb1eae18834e
source_content_hash: 736b1054f69bbf3baeed0072ff8182b602a63d1540f0503e99d822d21107b87b
source_summary_hash: 8fc5b9405dc6293351851156041bbbe526cf3e18c309ce94be87d4968cfdda57
generated_at: '2026-11-16T11:21:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These IDs allow developers to identify specific tool calls requested
  by the model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:33+00:00'
  input_hash: 441c907221de10fb3e23fdabe16a468da59a35ee3b9908333a6142fccc5585f3
---

# Gemini API updates: tool combinations, context circulation and Maps support for Gemini 3

The blog introduced combining built-in tools such as Google Search and Google Maps with custom functions in a single request, while retaining tool calls and responses so subsequent calls and conversation turns could reuse their context. Each call received a unique ID for matching asynchronous or parallel responses, and Google Maps grounding expanded to the Gemini 3 family to supply place, business and commute information. These features also supported the generateContent API at the time, while Google recommended the Interactions API for its server-side state management and unified reasoning traces.

## Practical use

The search-and-inventory example provides a reference for connecting public information retrieval to internal business functions, while call IDs help diagnose response matching during parallel tool execution.

## Evidence and limitations

Claims about reduced latency, simpler orchestration and more accurate location-aware responses were not accompanied by quantitative evaluations. The code illustrates functionality and does not establish reliability in complex business workflows.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tooling-updates)
