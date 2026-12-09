---
article_id: 4346a676d698d15a2edc
source_content_hash: 6cae229aa65e89195582510f3d740f810124f4acfdea4def1e3c60fcd4735b65
source_summary_hash: 0d04cff4ed79e2515e6f6d61c5ddf37697c2b99ee14d3a12ffc1f4f4194851ab
generated_at: '2026-12-09T00:50:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: mid-conversation system instruction and tool changes are available
  in preview
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:54+00:00'
  input_hash: a5b56b7eadc9e1c980421cf45267110f87608f66f0f91fab8659f78a7cd3d67c
---

# Introducing mid-conversation instructions in the Gemini API

The Gemini Interactions API (preview) now supports a system_input step that can be sent mid-conversation to update system instructions at any time, plus dynamic addition and removal of function tools via added_tools and removed_tools, while preserving prompt caching from earlier turns. Previously, developers could only disguise instructions as user messages (lacking authority) or rewrite top-level instructions/tools, which invalidated cache and increased cost and latency. system_input takes effect at the same level as top-level system instructions and takes precedence over user messages, with the latest instruction winning on conflict; it is in public preview for all Gemini 4 models, with instruction tokens billed at standard input rates and no separate fee.

## Practical use

Developers can implement mid-conversation rule updates, permission switching, tool add/remove, and long-range instruction reinforcement in multi-turn agents. Example code shows the Python SDK usage, including inserting a system_input step before user_input and retrieving an audit trail.

## Evidence and limitations

The feature is in public preview and only supports function tool updates via the v1beta endpoint, not MCP server tools; only one system_input step per turn is allowed and it must precede user_input. The blog stresses it is only an orchestration control: the application backend must still authorize every function call, and untrusted user content should not be placed in system_input.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates)
