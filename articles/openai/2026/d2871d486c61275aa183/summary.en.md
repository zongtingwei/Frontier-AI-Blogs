---
article_id: d2871d486c61275aa183
source_content_hash: 0bb146ebe15354eb543d17bb2bea7bdfac1c7672b40faf7ee489838892d1b61b
source_summary_hash: 519877401d6afc4a85032541823eb19d5f8c6501e3dd38bba3c8c881c46edbda
generated_at: '2026-11-13T10:45:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The Context Graph gives agents a structured, up-to-date record they
  can query directly.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: fb6b4a71fdffa58b65a95286fc221fa0a724d5fd176183775277e67692b493d2
---

# V7 cuts costs 78% while boosting accuracy with GPT-5.6 Luna

The article describes how V7 Go extracts entities, relations, and cited facts from enterprise documents to build a Context Graph, then routes tasks to different models by complexity. V7 reports GPT-5.6 Luna cuts per-document costs by 78% versus GPT-5.4 mini, with the page also listing an 11.6 percentage-point accuracy improvement; on the hardest graph query tests, GPT-6 Astra scored 89% versus GPT-5.6 Sol's 78%.

## Practical use

Provides an architecture reference for document-intensive enterprise agents: a traceable graph structure for long-term context, RAG for supplementary retrieval, and per-task model selection across extraction, reasoning, and tool calling.

## Evidence and limitations

Metrics come mainly from V7's own tests and customer cases, without disclosed test sets or full methodology; accuracy figures correspond to different tasks (graph queries, extraction, or workflows) and cannot be mixed. The comparison basis for the 11.6-point improvement is not detailed, and it cannot be attributed to any single architectural change.

[Source](https://openai.com/index/v7)
