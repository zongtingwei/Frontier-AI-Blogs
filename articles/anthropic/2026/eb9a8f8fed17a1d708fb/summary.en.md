---
article_id: eb9a8f8fed17a1d708fb
source_content_hash: d43cef2316b042ef681b47f4b57af8f4380339912d9d76f02c01f1ccc0379ba9
source_summary_hash: 34ecb03bfb6e1fd5740b87aa501d8a0b6556ffb6461bd8b85d7948d2babd0e78
generated_at: '2026-12-04T12:17:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Each row shows the session, its last response, and when
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:38+00:00'
  input_hash: e83c53f736542ea47baf0bd4c18c9d6c7acc8e78ae230ac3c714d9b63e497fe0
---

# Claude Code CLI Adds Agent View

The post announced Agent view in the Claude Code CLI, presenting running, waiting, and completed sessions in one list, with each row showing the session, its last response, and when it was last touched. Users could inspect the last turn and reply inline, press Enter to attach, open the view with the left arrow or claude agents, and run sessions in the background with /bg or claude --bg. It was a research preview on Pro, Max, Team, Enterprise, and Claude API plans.

## Practical use

This provides a concrete way to manage parallel Claude Code sessions, identify sessions awaiting input, respond to recent turns, and reattach to selected sessions.

## Evidence and limitations

At the time it was a research preview limited to the listed plans, and the post gave no session-count limits, performance data, or reliability results.

[Source](https://claude.com/changelog/claude-code-agent-view)
