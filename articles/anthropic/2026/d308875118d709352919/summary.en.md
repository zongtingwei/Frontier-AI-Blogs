---
article_id: d308875118d709352919
source_content_hash: 7eae8ea93e50c742280f1d7a32aa60e207258c4999bc9ddbb8b0f8cf867f8918
source_summary_hash: cff9c75b70d069126bc72c8184576fd34127361861dc81d25814bdfc42312d81
generated_at: '2026-12-13T12:40:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Keep CLAUDE.md under 200 lines, give it an owner, and review changes
  to it like code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:06+00:00'
  input_hash: 26f68a35cb3eb352e02c6433d1d3c3318541775b2330ef22aba255a187ed6bf3
---

# Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents

The blog describes seven ways to customize Claude Code behavior: CLAUDE.md files, rules, skills, subagents, hooks, output styles, and appended system prompts. A table compares each method by load timing, compaction behavior, context cost, and appropriate use cases, along with common misuse examples—rules that must reliably execute belong in hooks rather than CLAUDE.md, long workflows belong in skills, and path-specific rules should carry a paths scope.

## Practical use

Helps developers choose the right carrier for each instruction based on load timing, context cost, and enforcement authority—for example, keeping a root CLAUDE.md under 200 lines, using hooks for deterministic automation, skills for procedural content, and subagents for isolated side tasks.

## Evidence and limitations

The content is an official Anthropic usage guide, i.e., product guidance rather than an experimental evaluation; specific behavior may change with Claude Code version updates.

[Source](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
