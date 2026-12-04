---
article_id: cb256239c5c702dd490d
source_content_hash: 30fdaa45d3db5042a5116eabca23a5ecd027c038c8df69a2b0ea82bac46c1497
source_summary_hash: 418fb2fa3cc0a5cedbf160245bb666c16daa19f97ef38d364064a2c9a7ece05f
generated_at: '2026-12-04T12:16:48+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: inherits the full conversation and its prompt cache, instead of starting
  from a blank context
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:48+00:00'
  input_hash: f07ee4b255678d4b11b0966bc6853899685197cc26cf1761f6ffbfd6e5a7414e
---

# Forked Claude Code subagents inherit conversation context

The changelog states that forking is enabled by default in Claude Code. A subagent started with `subagent_type: "fork"` inherits the full conversation and prompt cache instead of starting with blank context; in interactive sessions, agent spawns that are not teammates also run in the background by default, allowing continued work.

## Practical use

Forking lets subagents use prior discussion and cached context, while background execution reduces interruption to the main workflow.

## Evidence and limitations

Full context inheritance applies to fork-type subagents, and default background execution is described only for non-teammate agents in interactive sessions.

[Source](https://claude.com/changelog/claude-code-subagent-forking)
