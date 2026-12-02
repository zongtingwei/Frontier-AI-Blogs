---
article_id: 056cf0b58a3dbace6833
source_content_hash: 4b3b7266496008415e8828c79913d0f0b20a2ed9fab054677af9fe7c014be93d
source_summary_hash: 8e8694331e6785a4b7937eb16a281349f667024d065b76b4ed7f4f8ca35925ad
generated_at: '2026-12-02T01:36:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Tool Retrieval lets your agent keep its full tool library on standby
  and load parameter schemas only when the current task needs them.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:36:56+00:00'
  input_hash: c50a7b295f3109afefa00b8dfb0c4a1a18a28b89a0519503a59d76688e0ab8eb
---

# Introducing Tool Retrieval in the Gemini API

The Gemini API introduces Tool Retrieval in preview within the Interactions API. Developers add a `tool_search` tool and set `defer_loading: true` on tools, so the model sees only deferred tools' names and descriptions while parameter schemas are loaded server-side on demand within the same request, reducing input tokens and latency and improving tool selection accuracy. The feature supports server-side search (no self-built index needed) and client-managed retrieval, works with prefix caching and remote MCP servers, applies to Gemini 3.6 and later models (including all Gemini 4 models), and has no separate charge.

## Practical use

Useful for agents connected to many tools (tens to hundreds) to cut token costs and latency. The post includes Python code examples and the interaction.steps debugging structure, showing how to keep frequently used tools loaded while deferring long-tail ones for server-side or client-side on-demand loading.

## Evidence and limitations

The feature was in preview and limited to the Interactions API. Once loaded, deferred schemas count as input tokens in subsequent turns, so savings depend on actual tool library size and usage patterns; the blog recommends testing with your own traffic.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
