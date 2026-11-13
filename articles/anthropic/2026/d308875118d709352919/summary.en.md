---
article_id: d308875118d709352919
source_content_hash: fa0c75cfc6b9cc6bd3e7f730d2639649e12a75c0f615bdd8ee2fab90aec54c04
source_summary_hash: ecc7669ab6d4c8676d43d389d18100302f187d06c7b4d2d00953572b6817e85a
generated_at: '2026-11-13T10:47:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Build commands, directory layout, monorepo structure, coding conventions,
  and team norms all fit naturally here.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: cdd0866f7b1b4799434bfd27e821126de7147059ff5cc38ce697800fdd9af7c3
---

# Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents

The article compares seven behavior-customization mechanisms in Claude Code, explaining when each applies based on load timing, context cost, retention after compaction, and instruction weight. It recommends using CLAUDE.md for project common knowledge, path-scoped rules for local constraints, skills for reusable workflows, subagents for isolating side tasks, and hooks for automation, while distinguishing output styles from appended system prompts. For behavior that must be strictly blocked, it emphasizes enforcing constraints via hooks, permissions, and managed settings.

## Practical use

Serves as a decision reference for organizing team agent configurations, helping reduce irrelevant instructions occupying context long-term, and distinguishing textual instructions the model follows from enforced, execution-level controls.

## Evidence and limitations

It is a configuration guide of its time, not a comparative evaluation of how well each mechanism works. Although hooks trigger by event, prompt- and agent-type outputs still depend on model judgment, so not all hooks should be treated as deterministic enforcement.

[Source](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
