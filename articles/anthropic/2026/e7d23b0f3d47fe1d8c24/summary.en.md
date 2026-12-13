---
article_id: e7d23b0f3d47fe1d8c24
source_content_hash: 3d8390a649a6c9fb2fca88863262ce1e0871dfb6aaf20bd705660270c5383782
source_summary_hash: 9311f885e83416a9290bd38810a8c48846081b5b68e8fdc90a2bdffddf00d050
generated_at: '2026-12-13T12:41:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a subagent is an isolated Claude instance with its own context window
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:07+00:00'
  input_hash: 30e5ce76b75ba4cecf75da4a22cb4671c6569004bf495a39fe2f19bc2f0e5a9f
---

# How and when to use subagents in Claude Code

The article explains Claude Code's subagent mechanism: each subagent is an isolated Claude instance with its own context window that returns only results and can run in parallel with configurable permissions. It lists scenarios suited to delegation (research tasks, multiple independent tasks, unbiased review, pre-commit verification, staged pipelines) and four invocation methods: conversational prompts, custom subagents (.claude/agents/), CLAUDE.md rules, and Skills/Hooks automation. It also covers cases where subagents are unsuitable, such as sequential dependent tasks, edits to the same file, and small tasks.

## Practical use

Helps developers decide when to delegate, write effective prompts (clear scope, explicit parallelism, specified output format), and codify repeated workflows via custom subagents and CLAUDE.md; its rules of thumb (e.g., delegate when reading 10+ files or handling 3+ independent tasks) apply directly to daily coding workflows.

## Evidence and limitations

Content reflects Claude Code features as of publication; specific commands (/agents, /tasks, Ctrl+B) and config paths may change across versions. Efficiency claims are official experiential advice without quantitative benchmarks, so current behavior should be checked against official docs.

[Source](https://claude.com/resources/articles/subagents-in-claude-code)
