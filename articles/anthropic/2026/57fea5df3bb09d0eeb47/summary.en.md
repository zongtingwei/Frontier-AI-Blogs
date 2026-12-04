---
article_id: 57fea5df3bb09d0eeb47
source_content_hash: f8d468356e2febde71f586fc69827df80ae1d483970fd64ae2c4b678a8db5695
source_summary_hash: a59dc1335d5011e4231fe1a0004b497bd617ffa6842e107df97e9829fa0312ac
generated_at: '2026-12-04T12:17:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Code has an opt-in mode that renders the interface
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:33+00:00'
  input_hash: 27a005db6321f1527a9910c388e90e5f151326a70348efc0b28b801798cbcd9b
---

# Screen Reader Mode for Claude Code

The blog introduced an opt-in Claude Code mode that rendered the interface as plain text, allowing screen-reader users to follow what Claude was doing without the terminal layout getting in the way. It could be enabled with claude --ax-screen-reader, by setting CLAUDE_AX_SCREEN_READER=1, or by adding "axScreenReader": true to settings.

## Practical use

It gives screen-reader users three explicit configuration options for following Claude Code activity through a plain-text interface.

## Evidence and limitations

The mode was opt-in. The blog covered only Claude Code's interface rendering and did not provide compatibility testing or accessibility evaluations for particular screen readers.

[Source](https://claude.com/changelog/claude-code-screen-reader-mode)
