---
article_id: c53461f874416374d13f
source_content_hash: 87436ae93e1714708b8350be9fdbf4be1e1972c57b6d93604ef6bf8d167e4bd6
source_summary_hash: a3003733085a9a0593dad201d0f2b19607edb7c4959ca09a8b2616709e1ec3ea
generated_at: '2026-11-13T10:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Developers can send batches of up to 10,000 queries per batch.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 7c66d115346573f9d4891065a0d46d1a5d4eae58c0b8a642a9ba79f1150e0a13
---

# Introducing the Message Batches API

The article introduces the Message Batches API, which at the time supported up to 10,000 requests per batch, completed asynchronously within 24 hours, with input and output token costs 50% lower than standard calls, targeting non-realtime tasks such as summarization, classification, and large-scale evaluation. It was in public beta at launch; a later note says it became generally available in December 2024, with updated batch-processing support status for Amazon Bedrock and Vertex AI.

## Practical use

Offers a reference for cost-versus-wait-time tradeoffs in historical batch summarization, offline data analysis, and model evaluation, and shows a way to reduce the burden of managing parallel realtime requests.

## Evidence and limitations

Batch size, pricing, model support, and processing times are as described at the time of writing and do not reflect current API conditions; Quora's feedback on engineering convenience is a customer's own account.

[Source](https://claude.com/resources/articles/message-batches-api)
