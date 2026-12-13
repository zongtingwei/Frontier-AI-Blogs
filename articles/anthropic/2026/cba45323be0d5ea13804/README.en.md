# The New Rules of Context Engineering for Claude 5 Generation Models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

Anthropic reports that it trimmed the Claude Code system prompt by more than 80% for next-generation models like Claude Opus 5 and Claude Fable 5 with no measurable loss on internal coding evaluations. Key lessons include removing over-constrained legacy rules (such as bans on writing comments), dropping tool usage examples, moving instructions into tool descriptions, using progressive disclosure to split validation and code review into skills, and using code and HTML artifacts as higher-quality reference material. The post also suggests lightweighting CLAUDE.md, splitting skills into on-demand files, and using /doctor to trim context.

## Practical use

Directly applicable to optimizing CLAUDE.md, skills, and system prompts in Claude Code: delete outdated constraints, condense repeated instructions, adopt progressive disclosure, and use /doctor to check trimming automatically; also useful guidance for assembling context in custom agent harnesses.

## Evidence and limitations

Findings rest on Anthropic's self-reported internal coding evaluations and Claude Code experience, apply to the Claude 5 generation models described in the post, and may not hold for older models or non-coding scenarios; the specific evaluation metrics behind the 80% reduction are not listed.

[Source](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
