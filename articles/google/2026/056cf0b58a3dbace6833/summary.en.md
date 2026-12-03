---
article_id: 056cf0b58a3dbace6833
source_content_hash: f47bae176d6b2896178d7318d8e4ee3d74ea32d7ae7d07c2bb83ee2fb8c0b73d
source_summary_hash: 8aadf40847a6884b5ba7d80bb542f12685c727b9cfe829d25c2a8679b6a67ddb
generated_at: '2026-12-03T01:54:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: sending every full parameter schema on every request adds up fast
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:45+00:00'
  input_hash: 93587488714a32c6b952de555cc184bc93edc36e970ffae2c593ba2054af3e8b
---

# Introducing Tool Retrieval in the Gemini API

The Gemini API introduces Tool Retrieval in preview within the Interactions API. Setting defer_loading: true on tools and adding a tool_search tool keeps parameter schemas out of context; the model calls tools by name and description as needed, and the API loads the full schema and completes the function call within the same request, with search, loading, and invocation all recorded in interaction.steps. The feature supports server-side search (no self-built index), client-managed retrieval, on-demand loading for remote MCP servers, and is compatible with prefix caching.

## Practical use

Helps agents connected to many tools (tens to hundreds) reduce input tokens, lower latency, and improve tool selection accuracy. Google states there is no separate charge; schemas are billed as standard input tokens, and loaded schemas are billed the same as pre-declared tools, though developers should evaluate based on their own traffic.

## Evidence and limitations

The feature is in preview, applies only to the Interactions API, and requires Gemini 3.6 and later models (including all Gemini 4 models per official reports). Savings depend on the ratio of unloaded to loaded schemas, and the blog recommends users measure this themselves; the example code reflects the documentation at the time of writing.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
