---
article_id: 4a6aa459c4c33d53a23a
source_content_hash: a1323ca02fafe8395ee0554a31245c9aebf942bb3d726339813ea822ff962916
source_summary_hash: dd0d053814593cb0f908599a9b58222c32e2aad64c497d4e6f991ee3f8da3236
generated_at: '2026-12-13T12:40:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A mod is a small JavaScript or TypeScript file that runs inside your
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:12+00:00'
  input_hash: 3db218a814cdc3252ed5b5cfb00af71ed0a09a0090525b3fd69fa157f2628db8
---

# Getting started with Claude Code mods

This tutorial introduces Claude Code mods: JavaScript/TypeScript plugin modules that run inside a session, register hooks via register(on), and can observe, rewrite, or intercept events and draw custom UI. Starting from an empty folder, it builds an ~80-line Token Weather mod (showing a context-window usage forecast above the prompt) and demonstrates two examples: Blast Radius (a confirmation panel for risky Bash commands) and Replay Theater (replaying the round's file edits diff by diff), also covering validation, testing, and sharing via the marketplace. Mods are enabled by default and require Claude Code 2.1.287 or later.

## Practical use

Serves as a hands-on guide to writing your first Claude Code mod, covering the hook chain (observe/rewrite/answer actions), $.state persistence, hot-reload caveats, and tools like claude plugin validate/test; sample code can be compared against the anthropics/claude-code-playground repo.

## Evidence and limitations

It is an official tutorial based on a specific version's (2.1.287+) API, so interface details may change across versions. Blast Radius's author notes it is only a safety net, not a permission system—reading command text cannot intercept $() wrappers, aliases, or script invocations. At publication time, Anthropic's official Claude Code repo contained a mods/ directory with official mod source code and tests for reference.

[Source](https://claude.dev/blog/getting-started-with-claude-code-mods)
