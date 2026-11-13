---
article_id: aa0466963d7a78244dec
source_content_hash: 9c283a7a7b33a2006cb7136f52f8d405e5fcacb9efb2b53bb9432eebb8f2e1c4
source_summary_hash: f8117c55621fe948ae2387b4e88bcba12eb13ca26f34531358c944295e464f3d
generated_at: '2026-11-13T10:56:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: replaces five separate models for text search, text similarity, and
  code search
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:14+00:00'
  input_hash: 572968ed7f37d5414185d943b8395ccd4cb1bc2303787af574b9dd071e8c58eb
---

# New and Improved Embedding Model

The article introduces text-embedding-ada-002, a single model that consolidates the previous five models for text search, text similarity, and code search. OpenAI reports that it outperforms the older models on search and sentence similarity tasks while performing comparably on text classification. Context length increased from 2048 to 8192 tokens, embedding dimension dropped to 1536, and pricing is 99.8% lower than the older Davinci model, aiming to simplify integration and reduce costs for long-document and vector-database applications.

## Practical use

Useful for understanding how a unified embedding representation simplifies retrieval systems, and how context length, embedding dimension, and pricing affect engineering choices.

## Evidence and limitations

The model did not outperform text-similarity-davinci-001 on the SentEval linear-probe classification benchmark. Performance and pricing figures are as reported at the time, and specific classification tasks still require comparative validation.

[Source](https://openai.com/index/new-and-improved-embedding-model)
