---
article_id: d6cfbbaee6ce130d849c
source_content_hash: 7f055ee62d9b207b8a627a07a871c0291a3ea7c0e0eee5284547c633e904d0c9
source_summary_hash: 630a22f5c01aacf551e423f15d3d3ccbc4772eae9731d24485a44f2b7f8d2903
generated_at: '2026-12-04T12:15:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: through the Claude API, without changing your session's effort setting
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:53+00:00'
  input_hash: 556bb275b662e36fd465f1d5818c9c1fbef54ecaa146ddfe64245ce4e122da11
---

# Type ultrathink to Raise One Turn to xhigh Effort

The blog explained that typing `ultrathink` in the terminal could raise that turn to `xhigh` effort through the Claude API on Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5, and Claude Fable 5.1 without changing the session's effort setting. Typing it while Claude was working raised the rest of that turn, and the feature required Claude Code 2.1.311 or later. The word appeared in rainbow colors only where it could raise effort—not when quoted, part of a file path, or blocked by a lower effort limit; on unsupported providers such as Amazon Bedrock, users had to set the effort level instead.

## Practical use

Users could temporarily increase effort for a specific turn while preserving session settings and use the color indicator to check whether the command would take effect.

## Evidence and limitations

Support was limited to the listed models, the Claude API, and the specified Claude Code version, and some providers did not support it. The original text did not compare output quality, speed, or cost.

[Source](https://claude.com/changelog/claude-code-ultrathink)
