---
article_id: cba45323be0d5ea13804
source_content_hash: a570ccfad6297e41d334dca50118322332948b84c6edeb54f2e2e7a2a6173d5c
source_summary_hash: 4a93dc2b9121e6f5f569fd2ff869caccfe7c820b4ce6dfc71ce8628440bdc3e1
generated_at: '2026-12-13T12:40:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We removed over 80% of Claude Code's system prompt for more advanced
  models. How to apply the lessons
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:13+00:00'
  input_hash: 76b4a42270441b5732ff5536132cc100cd873800f12af3fb00e3357e71b91f1e
---

# The New Rules of Context Engineering for Claude 5 Generation Models

Anthropic reports that it trimmed the Claude Code system prompt by more than 80% for next-generation models like Claude Opus 5 and Claude Fable 5 with no measurable loss on internal coding evaluations. Key lessons include removing over-constrained legacy rules (such as bans on writing comments), dropping tool usage examples, moving instructions into tool descriptions, using progressive disclosure to split validation and code review into skills, and using code and HTML artifacts as higher-quality reference material. The post also suggests lightweighting CLAUDE.md, splitting skills into on-demand files, and using /doctor to trim context.

## Practical use

Directly applicable to optimizing CLAUDE.md, skills, and system prompts in Claude Code: delete outdated constraints, condense repeated instructions, adopt progressive disclosure, and use /doctor to check trimming automatically; also useful guidance for assembling context in custom agent harnesses.

## Evidence and limitations

Findings rest on Anthropic's self-reported internal coding evaluations and Claude Code experience, apply to the Claude 5 generation models described in the post, and may not hold for older models or non-coding scenarios; the specific evaluation metrics behind the 80% reduction are not listed.

[Source](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
