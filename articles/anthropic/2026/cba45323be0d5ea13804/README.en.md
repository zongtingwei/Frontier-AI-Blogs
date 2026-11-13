# The new rules of context engineering for Claude 5 generation models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

The team removed over 80% of the Claude Code system prompt for models like Claude Opus 5 and Claude Fable 5 and observed no measurable loss on their coding evaluations. Key lessons: reduce repetition, conflicts, and over-constraining; put tool-usage instructions in tool descriptions; and provide details via on-demand skills and files. The authors recommend keeping CLAUDE.md concise, highlighting codebase-specific caveats, and using code, tests, and prototypes as concrete references.

## Practical use

Provides actionable guidance for streamlining agent system prompts, skills, and project instructions, useful for diagnosing instruction conflicts and designing on-demand context structures.

## Evidence and limitations

Conclusions come from official internal experience and briefly described coding evaluations, without disclosed evaluation sets, statistical methods, or per-change contributions. It cannot be inferred that removing constraints suits other models and tasks.

[Source](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
