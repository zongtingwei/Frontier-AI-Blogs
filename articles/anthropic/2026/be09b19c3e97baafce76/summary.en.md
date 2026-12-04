---
article_id: be09b19c3e97baafce76
source_content_hash: d32b7c2dea0460f2dd5311aff0c36633a543abff68be4886fafe1df43ebf9774
source_summary_hash: 5d874d8791ee4f62d54b66679237002597b42f1c82c22e25fab993382a5b7ef3
generated_at: '2026-12-04T12:16:35+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: After about 54 minutes idle, a conversation of 200K tokens or more
  gets compacted
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  input_hash: b3c87a63db8b4e4d21215fd1abc6f8d942eb46d41760ac49cbcabe095f712c6d
---

# Claude Code Compacts Long Conversations Left Idle

The changelog describes automatic compaction for long terminal conversations. After about 54 minutes idle, a conversation containing at least 200K tokens is compacted just before the one-hour prompt cache expires, so the next message does not need to reprocess the entire conversation. A line beginning with "Compacted while idle" appears. CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS changes the 200K-token minimum, while "idleCompaction": false in settings.json disables the behavior. Either option requires Claude Code 2.1.290 or later.

## Practical use

Users can reduce repeated processing when returning to long sessions and can tune the token threshold or turn off automatic compaction.

## Evidence and limitations

The behavior applies only when the idle-time and token conditions are met, and configuration requires version 2.1.290 or later. The post provides no measurements of information preservation or actual cost changes after compaction.

[Source](https://claude.com/changelog/claude-code-idle-compaction)
