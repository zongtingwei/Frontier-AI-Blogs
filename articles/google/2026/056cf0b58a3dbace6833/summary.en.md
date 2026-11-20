---
article_id: 056cf0b58a3dbace6833
source_content_hash: b4ee2a941b7cfd26272ba784a1b03097c28201c6c207f15572dec06bcdb251d5
source_summary_hash: f05229042142210a1b64552efe0a62d196882ebbc85117a79a22d23a383105e4
generated_at: '2026-11-20T00:37:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Tool Retrieval lets your agent keep its full tool library on standby
  and load parameter schemas only when the current task needs them.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-20T00:38:17+00:00'
  input_hash: 39febd8d6bcf08af9023bc19b2aee4075db668729e1cf8690c3be2b3417cd2a8
---

# Introducing Tool Retrieval in the Gemini API

The Gemini API introduces Tool Retrieval in preview within the Interactions API. Developers add a `tool_search` tool and set `defer_loading: true` on tools they don't want exposed immediately, so the model sees only names and descriptions while parameter schemas stay out of context; when needed, the model requests a tool by name and the API loads the full schema and completes the function call within the same request, with steps recorded in `interaction.steps`. The search runs server-side with no index to build, is compatible with prefix caching and remote MCP servers, and supports client-side retrieval declared via `execution: "client"`. There is no separate charge; enabling the feature adds a small fixed block of input tokens, and loaded schemas are billed as regular input tokens.

## Practical use

Helps agent developers maintaining large tool libraries (tens to hundreds of tools) reduce input token overhead, lower latency, and improve tool selection accuracy; sample code shows both server-side and client-side retrieval implementations.

## Evidence and limitations

The feature was in preview and only supported the Interactions API on Gemini 3.6 and later models (including the Gemini 4 series). Token savings depend on the actual proportion of schemas loaded, and Google recommends benchmarking with your own traffic.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
