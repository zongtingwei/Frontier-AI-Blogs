---
article_id: 6440910907971001861d
source_content_hash: 97c0b8e26e0ddb8b1b3cc122e4c5eb4ea6c71528a86e04925c1f32753d67759a
source_summary_hash: 49f99b60ee873def76da430174b00592bbeb2c1009561bee64d20842e39108ae
generated_at: '2026-12-04T12:17:08+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: You can add or remove tools from one turn to the next
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:08+00:00'
  input_hash: 2f80d398da27a4cd2981ce6f5a2ac8b00d3877a7af0f9b612459c44f9881cd9f
---

# Change tools during a conversation while preserving the prompt cache

The changelog states that a conversation's tool list no longer has to remain fixed: tools can be added or removed between turns while the prompt cache stays intact. An agent can therefore pick up a tool when a task requires it and retain the cache savings; requests must include the mid-conversation-tool-changes-2026-07-01 header.

## Practical use

It helps developers adjust an agent's toolset to the task without losing the existing prompt cache when the tool list changes.

## Evidence and limitations

The capability was in beta on Claude Fable 5, Claude Mythos 5, Claude Opus 5, and Claude Opus 4.8. Support for other models is not stated, and actual cost savings are not quantified.

[Source](https://claude.com/changelog/mid-conversation-tool-changes-beta)
