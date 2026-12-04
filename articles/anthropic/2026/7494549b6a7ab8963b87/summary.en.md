---
article_id: 7494549b6a7ab8963b87
source_content_hash: 8065d3ff7023b2a92efa0b65a8c58219ea12859b83a939c845eaa357303f585d
source_summary_hash: 0d17a0f54e3efd68cfc8951b7bbc3980145974476b5377af7ef72e80ff39131f
generated_at: '2026-12-04T12:17:32+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: and keep your prompt cache hits, so an agent gets new instructions
  without paying
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:32+00:00'
  input_hash: 20a71f100518ebfb8016973ef76ede0b4300ca73ab6f7c3d72e2bfed7d1d72f8
---

# Update System Instructions Mid-Conversation While Keeping the Prompt Cache

The post explains that, during a long session, a message with role system can be sent inside the messages array after a user turn while retaining prompt cache hits. An agent can therefore receive new instructions without paying to reprocess the conversation.

## Practical use

Developers can revise agent instructions during long tasks while reducing the cost of repeatedly processing the existing conversation.

## Evidence and limitations

Placement rules apply. Support at the time was limited to Claude Opus 4.8 on the Claude API, Claude in Amazon Bedrock, and Google Cloud.

[Source](https://claude.com/changelog/mid-conversation-system-messages)
