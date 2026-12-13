---
article_id: 7f293ab6c45e83f59c3c
source_content_hash: f142ed7c518c391e35ebb410af857069381758615584ffd12558e801de81cea9
source_summary_hash: f4e41a012afbd8992f760339aec0a5ed3706b46fe517fd38e34beeae0c8ff775
generated_at: '2026-12-13T12:41:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We've been using skills in Claude Code extensively at Anthropic with
  hundreds of them in active use
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:13+00:00'
  input_hash: 49fcd978b03c6e00c003e8639d8ef9db403f8f953c813bffd8dc0a6b7b05056d
---

# Lessons from building Claude Code: How we use skills

The blog shares Anthropic's experience using hundreds of skills at scale in Claude Code. It categorizes internal skills into nine classes (library usage, validation, data queries, workflow automation, scaffolding, code quality, deployment/ops, debugging, routine maintenance), noting validation skills have the biggest impact on output quality. Writing tips include highlighting gotchas, using folder structure for progressive disclosure, writing descriptions that state trigger conditions, empowering the model with scripts and hooks, and storing user configuration in config.json.

## Practical use

Helps developers design and organize Claude Code skills: a nine-category framework for finding gaps in a skill library, plus concrete writing and sharing practices (in-repo sharing vs plugin marketplace, logging usage with a PreToolUse hook). Readers can reference internal examples like signup-flow-driver and babysit-pr to design their own skills.

## Evidence and limitations

The content reflects Anthropic internal team practice at the time and is an experience report rather than controlled experimental findings. The nine categories are the authors' reference framework, not a definitive standard, and skills best practices are still evolving, so some configuration options and doc links may change with versions.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills)
