---
article_id: 95e83a5f41592ba8a7fa
source_content_hash: 58666400bb87a9e1e8d50e1826d1da790aeb5a1464fa3cfc10eea628cc154c30
source_summary_hash: 5561faed0b7251c20c3609c76009a301e13dafa55f46ef22550e43423b050397
generated_at: '2026-12-04T12:18:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Per-message effort works on Claude Fable 5.1, Claude Mythos 5.1, and
  Claude Opus 5 on the Claude API.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:51+00:00'
  input_hash: 6168aad750c34da7e11f4eaaa15de87a7b7bb02702946c29cfe934780b6638bc
---

# Claude API adds mid-conversation effort and system message controls for long conversations

The post describes three beta features for the Claude platform: a system message containing output_config.effort lets you change the effort for subsequent turns mid-conversation while preserving prompt caching; setting clear_at to next_user_message makes a system message render only for the current turn, then remain in history without counting toward token cost; and setting thinking.display to updates shows short progress notes Claude writes between tool calls. The corresponding beta headers are mid-conversation-output-config-2026-07-01, mid-conversation-system-clear-at-2026-08-21, and thinking-display-updates-2026-08-18.

## Practical use

When building long-conversation or agent applications, you can adjust effort per turn, inject system instructions that apply to a single turn, and show end users work progress while controlling token cost and caching.

## Evidence and limitations

All three features are in beta and enabled via beta headers. Per-message effort was at the time only supported for Claude Fable 5.1, Claude Mythos 5.1, and Claude Opus 5 on the Claude API.

[Source](https://claude.com/changelog/mid-conversation-effort-and-system-context)
