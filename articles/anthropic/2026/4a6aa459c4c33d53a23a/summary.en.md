---
article_id: 4a6aa459c4c33d53a23a
source_content_hash: 5a6a7b0ed431630375fdeffa123162d99e75e627c0fc0848cdb37e3a77a02a14
source_summary_hash: c768007a7e735d83ba10bcfd310ea8d3c42d0426b8a5778305716861267c8216
generated_at: '2026-11-13T10:46:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A mod is a small JavaScript or TypeScript file that runs inside your
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: 93d6741ff228778325c947f44f51de71041eafda6cccc82d4f7d2e2fbd799cc5
---

# Getting started with Claude Code mods

Using Token Weather, a mod that displays context usage, as an example, the article explains the then-current Claude Code mod plugin structure: event hooks, UI drawing, hot reloading, state persistence, and testing/release workflows. A mod is a persistent in-session JavaScript or TypeScript module that can observe, rewrite, or directly respond to events through hook chains, using host state to retain data across reloads. The tutorial also shows Blast Radius for reviewing dangerous commands and Replay Theater for stepping through file modifications.

## Practical use

Provides reusable plugin development steps, useful for building context dashboards, team workflow prompts, and modification-review interfaces, with particular detail on state persistence and event-chain collaboration.

## Evidence and limitations

The tutorial targets Claude Code 2.1.287 and later as of writing, APIs may change, and some characters in the provided text are garbled; the command-review example can be bypassed via aliases or scripts and cannot replace permission rules, and third-party mods carry Claude Code's access capabilities.

[Source](https://claude.dev/blog/getting-started-with-claude-code-mods)
