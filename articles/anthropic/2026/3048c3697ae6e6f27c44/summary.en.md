---
article_id: 3048c3697ae6e6f27c44
source_content_hash: 514fc826232d62aa800ac7a68cd374996624e696864e3e491921d2fbe0b416e6
source_summary_hash: 7791d9d4e4a41552f02b9a3263fa85906a0861482c134c436bb4b053fcea7ca4
generated_at: '2026-12-22T05:58:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the API no longer guarantees that a response matches your schema
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:49+00:00'
  input_hash: 086cc46f536eaac9623777fef7b1c165de48c8be1d1aae373cc74002d04b8df8
---

# Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6

The official changelog describes a breaking change: Claude Opus 5.6 and Claude Sonnet 5.6 now use Structured Outputs v2, and the API no longer guarantees that responses match your schema, for both JSON outputs and strict tool calls. When a response cannot match the schema, it ends with a new stop reason `schema_enforcement_failed`; on Amazon Bedrock it temporarily returns a 400 error.

## Practical use

Helps developers using structured outputs or strict tool calls understand the changed API guarantees and handle the new stop reason and the Bedrock 400 error to avoid application crashes.

## Evidence and limitations

Only describes the structured outputs change for these two model versions; the Bedrock 400 error is marked as temporary behavior and may be adjusted later.

[Source](https://claude.com/changelog/structured-outputs-v2)
