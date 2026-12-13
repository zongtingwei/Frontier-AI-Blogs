---
article_id: 19a2c41ea49bcbe95d11
source_content_hash: 1e63c0da45d1026f3a3ecfdb33503d7109b1f49c9acab9399b6c9904aedd4dd1
source_summary_hash: 7448a4b2bdbe0b4739bfa6e898f911ad48b1b0c692cf21df7a83f21dc8069c3e
generated_at: '2026-12-13T12:40:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This prevents prior irrelevant context from being sent back to the
  model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:04+00:00'
  input_hash: 0bf8fa8c34734617ca859a8ca159b673a0516abdc2ef85bdac24d89921323350
---

# Maximizing the value of your Claude Code sessions

The blog explains Claude Code session cost drivers: token pricing depends on model, input/output type, and prompt cache hits, with output tokens about 5x input price and cache reads 0.1x. Session cost depends on tokens entering context, number of turns, and parallel contexts. Recommended practices: run /clear between tasks, avoid switching /model or /effort mid-session (which breaks the cached prefix), use @-mentions to attach files instead of Read calls, silence noisy commands or delegate them to subagents, run /context in a new session to check preloaded content, and /compact before leaving while cache is still valid.

## Practical use

Directly actionable steps to reduce Claude Code usage and subscription limit consumption. Also clarifies that /rewind beats /compact, cache expiry (1 hour for subscriptions, 5 minutes API default), command outputs over 30000 characters are written to files, MAX_THINKING_TOKENS=0 disables thinking, and /autocompact 200k restores auto-compaction.

## Evidence and limitations

Based on Claude Code pricing and caching as described at publication; cache durations and version-specific features (like /autocompact in v2.1.221+) may change. The price multipliers (5x, 0.1x, 2x) are official figures, but actual billing follows current official pricing.

[Source](https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions)
