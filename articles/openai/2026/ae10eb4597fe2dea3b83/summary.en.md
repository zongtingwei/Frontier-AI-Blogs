---
article_id: ae10eb4597fe2dea3b83
source_content_hash: 7fdc985d96457fac3505b2cd1a180adfb154b7e3a04feb5e754496458c43fd81
source_summary_hash: 891baf16ee12f4f6b2d2ad13ee7d7e4dd7aaac950553a80d77a2c0dfe177d464
generated_at: '2026-11-13T10:48:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the agent executes the tool call and appends its output to the original
  prompt.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: fd72f8d2fd0bf6258f75275d03071d92ba7e01df7089a94b7db7d9e22b2bd909
---

# Unrolling the Codex agent loop

The article explains how Codex coordinates user, model, and tools via an agent loop: organizing instructions and environment context, requesting reasoning through the Responses API, and appending tool results to the context until the model returns a message ending the turn. It further covers role priority, streaming events, the relationship between stateless requests and zero data retention, improving cache hit rates by keeping prompt prefixes consistent, and managing the context window through conversation compaction.

## Practical use

A practical reference for building software agents on context organization, tool calling, and performance optimization, especially for debugging cache invalidation caused by config changes or tool ordering.

## Evidence and limitations

The content describes Codex's implementation at the time, with no independent performance benchmarks; the article notes the Codex sandbox only constrains its bundled shell tool, and MCP tools require their own safeguards.

[Source](https://openai.com/index/unrolling-the-codex-agent-loop)
