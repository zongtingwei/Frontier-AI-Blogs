---
article_id: 02cd8fad30342ba9fd33
source_content_hash: ce37137894187d20feed9c851f0a054edc6d173051f96b8e9aab62d16bf1e1ea
source_summary_hash: 1ab23315055a0a4c4384be20d24fa9c9cf8e60652f2839c9a29c8931b8c7f346
generated_at: '2026-11-13T10:56:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Decagon fine-tuned GPT‑3.5 to rewrite customer queries before they
  enter retrieval-augmented generation (RAG) workflows.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:13+00:00'
  input_hash: 8114e66ecc05e7d7253c823d230ca787634ddf90fa4fc421a04032e092609d3d
---

# Decagon and OpenAI Build Scaled Automated Customer Support

The article describes how Decagon combines multiple OpenAI models in its customer support pipeline: a fine-tuned GPT-3.5 rewrites queries before they enter retrieval-augmented generation (RAG), GPT-4 handles complex decisions and API operations, and workflows are configured per customer's business logic. One large customer reportedly had 91% of its global support requests handled automatically without human involvement. The case also highlights rapid evaluation of new models and deployment infrastructure, while voice support remains at an exploratory stage.

## Practical use

Offers an engineering reference for support systems: selecting models per subtask, rewriting queries before retrieval, and combining business rules with agent operations.

## Evidence and limitations

The 91% automation figure applies only to one customer's global support requests and is company-reported, with no independent audit, error-rate, or satisfaction data; it cannot be taken as evidence of results across all customers or end-to-end service quality.

[Source](https://openai.com/index/decagon)
