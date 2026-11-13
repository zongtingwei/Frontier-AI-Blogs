---
article_id: 39f0f33146d8dde05c82
source_content_hash: 823fac16350e8be4ca21effac8df77e99d15779e3e9b54f051d09850cad0cae4
source_summary_hash: 9938538978246655b490a44fdb444ad652e1af588e551fa3f45602a2380ded7c
generated_at: '2026-11-13T10:45:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: He moved all AI context into its own repository
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: 67fe4f810c276050c07b7928d06428e9cb8e9d8c1e25462019da59dc818d81a7
---

# Onboarding Claude Code like a new developer: Lessons from 17 years of development

The article describes how Skyline maintainer Brendan MacLean applied new-developer onboarding methods to Claude Code, gradually building project understanding in a long-maintained codebase of over 700,000 lines. The team moved AI context into a separate repository guided by CLAUDE.md, encoded debugging and versioning conventions as skills, and connected test and support data via MCP. The maintainer reports completing the shelved Files View feature in two weeks, plus extended screenshot-diff checks and daily test summaries, emphasizing treating context as a continuously maintained project asset.

## Practical use

Provides actionable onboarding methods for large legacy codebases: start with limited tasks, version the context, unify documentation through skill references, and let the agent read real engineering feedback.

## Evidence and limitations

This is a single practitioner's experience report; the time savings were not evaluated against a control. Results depend on the maintainer's provided context, direction, and test infrastructure, and cannot be extrapolated to guarantee the same gains in other codebases.

[Source](https://claude.com/resources/articles/onboarding-claude-code-like-a-new-developer-lessons-from-17-years-of-development)
