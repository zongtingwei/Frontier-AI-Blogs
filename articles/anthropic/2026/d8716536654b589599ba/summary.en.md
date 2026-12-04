---
article_id: d8716536654b589599ba
source_content_hash: f1348cc04da16029ddf22543254e5ae75a402d619b3824649d911b72af8f9ad7
source_summary_hash: 67bef288631bf3e4da465b979cd8225d7c40fa534aabb172ffab8acdd4ab7316
generated_at: '2026-12-04T12:15:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude writes JavaScript that makes several tool calls in one step
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:56+00:00'
  input_hash: ee356ab2e5fc3137735e1368f80f1e2e05a1454f7cadc9e9432d8f70f78409ad
---

# Code Mode trims tool output in Claude Code

Claude Code gained Code Mode, an experimental opt-in in which Claude wrote JavaScript to make several tool calls in one step, rather than directly requesting calls such as Bash, Read, or Edit and reading each result before proceeding. The code could call MCP tools, feed one result into the next call, and return only what Claude needed, such as a Slack thread's message count instead of the whole thread; tool calls remained visible and Ctrl+O displayed the code. Off by default and subject to change or removal in any release, it worked in interactive terminal sessions with a Claude subscription or Claude Console account on Claude Opus 5.5, Sonnet 5.5, Haiku 5.5, or Fable 5.2; trying it required setting CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 and running claude on version 2.1.323 or later.

## Practical use

Combines multiple tool calls and filters verbose output while preserving visibility into calls and generated code for inspection.

## Evidence and limitations

It was unavailable through cloud providers or gateways and for organizations using HIPAA configuration or zero data retention. Additional requirements were listed in the documentation, and the experimental feature could change or disappear in any release.

[Source](https://claude.com/changelog/claude-code-code-mode)
