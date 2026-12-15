---
article_id: c77d5c8f4314732c4b21
source_content_hash: a87369d20d6d4f9d2c537d0c05daf2bd9e0e75c383eae7fa9a60fcbcd7673d0f
source_summary_hash: 011a4470c44d67ee2de0db7f8ca21cd0a44f8a3dda4c24361ee8ae9f7ebc0261
generated_at: '2026-12-15T03:51:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: If you're an admin of Claude Desktop on a third-party cloud and use
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:51:58+00:00'
  input_hash: 7f81861f879f2cc79e0cf592769eba6e30e4e51a2aa111884a5a0ef016a75dcc
---

# Suspend session deletion support ending and required migration

Administrators of Claude Desktop on a third-party cloud who used Suspend session deletion (sessionRetentionHold) had to act before 12 pm PT on December 17, 2026, or the idle sessions it preserved would be permanently deleted. Version 4.16336.0 and later ignore the setting and apply retention periods. Chats are deleted with their files, Cowork tasks with their uploads and outputs, and Code sessions with their conversations; uncommitted work in a chosen folder, projects, and memory remain.

## Practical use

To retain the sessions, first set chatSessionRetentionDays, coworkSessionRetentionDays, and codeSessionRetentionDays to 3,650 days in the configuration that sets them and in every per-group policy that sets any of them. After devices receive the new periods, remove sessionRetentionHold.

## Evidence and limitations

Deletion after the deadline is permanent, and users receive no warning in the app. All relevant configurations and per-group policies must be updated in the stated order before sessionRetentionHold is removed.

[Source](https://claude.com/changelog/suspend-session-deletion-ends-december-17)
