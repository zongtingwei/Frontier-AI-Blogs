---
article_id: bde495f576b9caa42036
source_content_hash: b2bb05438fe30d86cf77c5faed2dd4158bdd0e100c1e498902c75d7f94fd4663
source_summary_hash: 934d0f5a3c38584a6bb5b68f11ddac0abfdcb3490d1c06371f05902e26a6b895
generated_at: '2026-11-16T11:22:58+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Interactions API offers a single RESTful endpoint (/interactions) for
  interacting with models and specialized agents.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:58+00:00'
  input_hash: 2101c5e202815430b4ca2c957db725e22b12d2578a8a57179828805a2d565770
---

# Interactions API unifies model and agent access

The blog introduces the Interactions API, then entering public beta, with a single /interactions endpoint for Gemini models and the preview Deep Research agent. It provides optional server-side history management, a data structure for interleaved messages, thoughts, and tool results, background execution for long-running tasks, and remote MCP tool support. Google states that ADK and A2A already supported the interface, while custom agent integration and Vertex AI support remained planned; the actively maintained generateContent was still recommended for standard production workloads.

## Practical use

It supports evaluating interface designs for research agents and applications with complex tool use, particularly server-side conversation history, debugging interleaved events, and avoiding persistent client connections for long-running tasks.

## Evidence and limitations

The public beta interface was subject to breaking changes and supported most, rather than all, generateContent features; lower costs through increased cache hits were only a potential benefit, with no cost comparison provided, and planned capabilities should not be treated as released.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api)
