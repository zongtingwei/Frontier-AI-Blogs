---
article_id: a9914f0c8b63a36e5e70
source_content_hash: 1e3712ad70dcc6bd458483449446a3e19830322d7b977a367d26bbd956e6e0de
source_summary_hash: baa2778be24ec74ffb3407c6472ab0449a5ffca8a06b3efadc2d411a24769e84
generated_at: '2026-11-13T10:49:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This post outlines general patterns that have proven effective, both
  for Anthropic's internal teams
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 7bcd5193b4e0dd4b095a7e053f37c12dc2d3ed6ae52a4fc0de4d2efc5b62253c
---

# Claude Code: Best practices for agentic coding

The post compiles practices from Anthropic internal and external engineers: using CLAUDE.md for project context, configuring tool permissions, integrating with the CLI and MCP, and reusing workflows via custom commands. The core advice is to explore and plan first, then iterate against tests or visual targets while managing context and course-correcting; it also covers headless automation, independent review, and parallel worktrees.

## Practical use

Works as a reference checklist for building coding agent workflows: provide clear context, verifiable targets, and repeatable steps for generating, checking, and fixing code.

## Evidence and limitations

The page is explicitly marked unmaintained and moved to official docs, so commands and configurations reflect a historical version. The tips are not controlled-experiment findings, and skipping permission checks carries risks the original page itself notes.

[Source](https://www.anthropic.com/research/claude-code-best-practices)
