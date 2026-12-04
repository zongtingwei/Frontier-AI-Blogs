---
article_id: 8135256ef89c72df6ad5
source_content_hash: 48adf82fca649b5615c7dd811001da47d025fa7e4468d844a323f5a7262177bf
source_summary_hash: 7b371e04d5b96dd7ef1fe0aa35c8e19e854f4d6ba788878e825666fab0f88a96
generated_at: '2026-12-04T12:15:51+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Leave a conversation of 200K tokens or more idle for about an hour
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:52+00:00'
  input_hash: 6764d9857267b16aacb4abdb80e429c4f55dc340c4d7b4e05a4c96b502ac2a4c
---

# Idle Conversation Summaries in VS Code and Desktop

The changelog said idle compaction also ran in the VS Code extension and in Claude Desktop's Code tab for sessions on the local machine or over SSH. A conversation of at least 200K tokens left idle for about an hour was summarized; if the prompt cache had expired, the next message sent the summary instead of the whole conversation. Users saw the notice "a summary written while you were away" and could disable the feature by setting idleCompaction to false in settings.json.

## Practical use

Users handling very long coding sessions could understand how context changed after cache expiration and use the documented setting to control automatic summarization.

## Evidence and limitations

The trigger required at least 200K tokens and about an hour of idleness, and sending the summary instead of the full conversation depended on prompt-cache expiration. The changelog specified only these VS Code and Desktop contexts, not every session.

[Source](https://claude.com/changelog/idle-compaction-vs-code-and-desktop)
