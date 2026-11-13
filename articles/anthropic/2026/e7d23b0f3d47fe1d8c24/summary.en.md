---
article_id: e7d23b0f3d47fe1d8c24
source_content_hash: 18479ae576f979dd5861065eb73d4c55202f96800113a6d0d080146232d65d0d
source_summary_hash: 3147f3890d973d4eba308343c2a8f04edd74fc1ee75ef66a356ec0cfdb3dfbed
generated_at: '2026-11-13T10:48:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Subagents are self-contained agents that operate with their own context
  windows.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: d0dd377e058a3f8092cce56fcadb4dec8880a48bfc0273502e2ed050c186843b
---

# How and when to use subagents in Claude Code

The article explains how Claude Code subagents run code exploration, modification, or review in their own contexts and return only relevant results to the main session, suiting heavy material reading, independent tasks, and verification needing a fresh perspective. It maps the different roles of natural-language invocation, custom subagents, CLAUDE.md, skills, and hooks, recommending that teams first clarify task scope and deliverable format, then gradually automate repeated workflows while weighing startup overhead, dependencies, and parallel-edit conflicts.

## Practical use

Helps decide which code tasks are worth delegating, and design handoffs and permission configuration across research, implementation, and review in teams.

## Evidence and limitations

This is a usage guide without controlled efficiency measurements. Small tasks, tightly dependent workflows, and same-file edits may not benefit, and the subagents described cannot communicate with each other directly.

[Source](https://claude.com/resources/articles/subagents-in-claude-code)
