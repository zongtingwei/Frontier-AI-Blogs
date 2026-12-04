---
article_id: 1fad1ad0c50f28c1c395
source_content_hash: 2d063944517281fb0e069346c193e0a5c15d560d5955e4d76608bc1b50b71a21
source_summary_hash: 4d89d8b563adbb9769d07e5996c95f8f60808685a22595e070cd6ffb6458d915
generated_at: '2026-12-04T12:15:57+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Compliance API's remote session endpoints return transcripts of
  Claude Tag
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:58+00:00'
  input_hash: d57fec25bb047ad4ea17c3af2f34232684eeb7e25f95b874a96e992d80c84a9c
---

# The Compliance API Returns Claude Tag Sessions

The post says the Compliance API's remote session endpoints returned transcripts of Claude Tag sessions started in Slack, in beta for Claude Enterprise organizations, including sessions on a self-hosted runner pool. This allowed material handed to Claude in Slack to join chats and Cowork sessions in the same compliance review. An existing Compliance Access Key with the read:compliance_user_data scope was sufficient, with nothing else to enable. Sessions started by a mention belonged to Claude's agent rather than a person, so lists filtered by user_ids[] omitted them.

## Practical use

Compliance teams can include Slack interactions in their existing review process and account for the limits of user-based filtering.

## Evidence and limitations

The feature was in beta for Claude Enterprise. Mention-initiated sessions were excluded from user_ids[] filtered lists and therefore required separate consideration during retrieval.

[Source](https://claude.com/changelog/compliance-api-claude-tag)
