---
article_id: 62d57a203574d9e775ee
source_content_hash: 900d424915ee5a248516ff7e0e8b8c78e19326444cc243cf1a2955a7705ac2ef
source_summary_hash: 7f8be6a103587f0dab322a7b23e1563496c0553a131b207cf8cfdff472bcebb2
generated_at: '2026-12-04T12:17:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Fast mode now supports Claude Opus 4.8 and runs the model at 2.5 times
  its normal speed.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:33+00:00'
  input_hash: 28a532234d2aba43e3da6966e484626705675e4d9dbf0d73aab8afc53e2f687e
---

# Fast Mode for Claude Opus 4.8 Offers Higher Speed at Lower Cost

The post states that Fast mode supports Claude Opus 4.8 at 2.5 times normal speed, priced at $10 per million input tokens and $50 per million output tokens; Anthropic describes this as three times less expensive than Fast mode on earlier models. In Claude Code, /fast defaults to Opus 4.8, while Fast mode for Opus 4.6 is deprecated and those requests must move to Opus 4.8 or Opus 4.7.

## Practical use

Developers can assess Fast mode using the new price and speed figures and migrate requests still using Opus 4.6 Fast mode.

## Evidence and limitations

At the time, it was a research preview available only on the Claude API. The speed and cost comparisons are official product claims, with no independent testing provided in the post.

[Source](https://claude.com/changelog/fast-mode-opus-4-8)
