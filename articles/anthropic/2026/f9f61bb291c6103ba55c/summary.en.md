---
article_id: f9f61bb291c6103ba55c
source_content_hash: b044b032fbb258c28ecc9ef5c940e0efade8a1eea7af08bafe40b80005ecc75d
source_summary_hash: 98996dc367b53951a5d6109492ee243e0b826d5f5c1d34dd6756b488876031dc
generated_at: '2026-12-13T12:41:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: model performance degrades as context grows because attention gets
  spread
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:09+00:00'
  input_hash: e1366c6da494507a238a500fd4dbca355c4b3553433b684f87c2fa94c415f740
---

# Using Claude Code: Session Management and 1M Context

The article explains how Claude Code's context window, context rot, and compaction work, and presents five branching options: continue, /rewind, /clear for a new session, /compact, and subagents. Practical tips include starting a new session for new tasks, using rewind instead of corrective retries, and using subagents to isolate tasks that only produce intermediate noise, along with a decision table matching situations to tools.

## Practical use

Directly applicable to optimizing daily Claude Code session management: knowing when to compact, clear, or spawn a subagent reduces quality loss from context rot and bad compactions, and the /usage command shows consumption.

## Evidence and limitations

Based on the Anthropic team's experience with Claude Code's 1M context version and customer feedback; it is official practice advice with no quantitative benchmark data, and results vary by task type and usage style.

[Source](https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context)
