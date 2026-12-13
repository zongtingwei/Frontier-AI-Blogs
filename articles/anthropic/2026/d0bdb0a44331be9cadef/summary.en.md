---
article_id: d0bdb0a44331be9cadef
source_content_hash: 52ae926c9b5436b8e82a3ed4a8a27bc6ef5da533a8b24d8cf914a988e4a58763
source_summary_hash: bd41ee6006ce2fd94e0e50c0d2d7d863cc796ecf846b81861f8db2dc6509aaa9
generated_at: '2026-12-13T12:40:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we define loops as agents repeating cycles of work until a stop condition
  is met
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:57+00:00'
  input_hash: 1e7eaaa0bb02fac54e55fcd9301d29b2a0a48ad0c6435eafee87902df613fe75
---

# Loop engineering: Getting started with loops

The Claude Code team defines loops as agents repeating cycles of work until a stop condition is met, classifying them by trigger into four types: turn-based (triggered by user prompts), goal-based (/goal, controlled by deterministic exit conditions such as Lighthouse scores), scheduled (/loop and /schedule, for recurring tasks), and proactive (event-driven, no human present, composable with auto mode and dynamic workflows). The article also covers quality management approaches such as encoding verification steps in skills and using a second agent for code review, plus tips for controlling token usage via /usage, limiting intervals, and scripting deterministic work.

## Practical use

Provides developers using Claude Code with a comparison of loop types and an on-ramp: designing verification-focused SKILL.md files, setting /goal stop conditions, planning scheduled tasks, and running small pilots to control costs before scaling up.

## Evidence and limitations

Content is based on the Claude Code team's tooling and feature descriptions at the time of writing; dynamic workflows and /schedule are marked as research previews, so actual availability should be checked against official documentation. As an engineering practice guide, it offers no independent evaluation data supporting its effectiveness.

[Source](https://claude.com/resources/articles/getting-started-with-loops)
