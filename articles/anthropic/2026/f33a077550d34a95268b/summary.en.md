---
article_id: f33a077550d34a95268b
source_content_hash: e28c1db7bf7ee3e846ed8c6b0119059b550bd28fce7c5afe693f5334680216ba
source_summary_hash: 144da792a2921a70a6f3b23fd20a490dd95d16bb0247f135172bd9c1d1474eeb
generated_at: '2026-12-04T12:15:41+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Long agent conversations and requests with many images or documents
  are less likely
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:42+00:00'
  input_hash: 035245fa3d24aa0bccb8f8b05624ff0aba1433745c619876d4b01145c45e594a
---

# Messages API Request Limit Increased to 128 MB

The blog announced that requests to the Messages API and Token Counting API on the native Claude API could be up to 128 MB, increased from 32 MB. Long agent conversations and requests containing many images or documents were therefore less likely to require trimming first. Requests beyond the limit returned a 413 request_too_large error.

## Practical use

Developers can design long-conversation and multi-image or multi-document requests around the 128 MB limit and implement handling for the 413 error when it is exceeded.

## Evidence and limitations

The limit applies only to the native Claude API. Other platforms retain their original limits, ranging from 20 MB on Amazon Bedrock to 32 MB on Microsoft Foundry.

[Source](https://claude.com/changelog/messages-128mb)
