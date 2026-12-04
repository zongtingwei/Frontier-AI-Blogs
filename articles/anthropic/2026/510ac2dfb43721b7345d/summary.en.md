---
article_id: 510ac2dfb43721b7345d
source_content_hash: b4e2a5e76f4eb58225b3a5669621520fe113b04efd3f62685e106b88f9c8b54a
source_summary_hash: 9f55f9c95744f69681e772b0cac79417b204e86107330588fa82d8c6a4f960eb
generated_at: '2026-12-04T12:17:21+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the stop_details field on the response gives you a category
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:21+00:00'
  input_hash: c87eeebde7ad7c90e9ee7b32c5f282c80262357781de4a995b61e45fb40ee727
---

# Refusal Responses Now Explain Why

The changelog states that when Claude declines a request, the response's stop_details field provides a category (cyber, bio, or null) and a human-readable explanation. Applications can therefore route different kinds of refusals to appropriate next steps instead of presenting every user with the same dead end.

## Practical use

Developers can use the category and explanation to build differentiated refusal handling, routing, and user messaging.

## Evidence and limitations

The post describes the response field and its purpose but gives no integration examples or effectiveness data.

[Source](https://claude.com/changelog/refusal-stop-details)
