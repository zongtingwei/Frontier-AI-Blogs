---
article_id: 61c8d7575c4b70d87798
source_content_hash: d69d1da64e2afc2e93153e98dd7ffda5861541829ab59705966d0bda6110e485
source_summary_hash: 4b70bff5218e788b31ab6076fb93fcb65b2549d6cb9e5b72a5fff4032bc9da0a
generated_at: '2026-12-04T12:16:55+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: toggle /diff in Claude Code to open a panel beside the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:55+00:00'
  input_hash: 4b6a07bd35cb4c34393545615dd0c1313cdbb5be31ce4213195c7550201e35fd
---

# Claude Code adds a diff panel

In fullscreen mode, toggling `/diff` in Claude Code opened a panel beside the conversation showing uncommitted changes as Claude edited. Users could review Claude's work while it was happening and catch a wrong turn early, without switching windows or running `git diff`.

## Practical use

It enables timely inspection of actual edits during coding and can reduce rework caused by letting an unintended approach continue.

## Evidence and limitations

The panel shows uncommitted differences and is described only for fullscreen mode; visible diffs do not establish code correctness, so testing and human review remain necessary.

[Source](https://claude.com/changelog/claude-code-diff-panel)
