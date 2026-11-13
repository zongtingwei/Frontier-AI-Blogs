---
article_id: cba45323be0d5ea13804
source_content_hash: 69e47a751d1c0adfb1521a462cfbe56fab1c872b97fa53d245da5a56493e27f8
source_summary_hash: 42271d88209f4279a39854110e0ecf87658bfe869ae1caef7c04163f77de3da1
generated_at: '2026-11-13T10:47:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Overall, we found that we were overconstraining Claude Code, both through
  our system prompt
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: 947199983d25be2568abfe6171445a42d28c787e16faf208dff19a1f828ecb76
---

# The new rules of context engineering for Claude 5 generation models

The team removed over 80% of the Claude Code system prompt for models like Claude Opus 5 and Claude Fable 5 and observed no measurable loss on their coding evaluations. Key lessons: reduce repetition, conflicts, and over-constraining; put tool-usage instructions in tool descriptions; and provide details via on-demand skills and files. The authors recommend keeping CLAUDE.md concise, highlighting codebase-specific caveats, and using code, tests, and prototypes as concrete references.

## Practical use

Provides actionable guidance for streamlining agent system prompts, skills, and project instructions, useful for diagnosing instruction conflicts and designing on-demand context structures.

## Evidence and limitations

Conclusions come from official internal experience and briefly described coding evaluations, without disclosed evaluation sets, statistical methods, or per-change contributions. It cannot be inferred that removing constraints suits other models and tasks.

[Source](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
