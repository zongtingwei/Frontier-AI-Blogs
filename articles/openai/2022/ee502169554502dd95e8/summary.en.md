---
article_id: ee502169554502dd95e8
source_content_hash: d6b8526a8cb7c6d95ca29e290947fc1414fba34e6d3060590076ba89eaf07373
source_summary_hash: 273bdfdb4c6823f1dc86fc002f9f5a3dc1be56fd8b433d10f9df029d980f6bf1
generated_at: '2026-12-18T01:59:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new endpoint in the OpenAI API that makes it easy to perform
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:37+00:00'
  input_hash: 2aa26dcc8ef679d5de4672937365014322deac8fa1f562983917ca1ed7a76f99
---

# Introducing text and code embeddings

OpenAI announced a new /embeddings endpoint in its API, releasing three model families: text similarity (text-similarity-{ada,babbage,curie,davinci}-001), text search (text-search-{ada,babbage,curie,davinci}-{query,doc}-001), and code search (code-search-{ada,babbage}-{code,text}-001). Embeddings map text or code into a high-dimensional space, where semantic similarity is compared via dot product (cosine similarity), enabling clustering, classification, information retrieval, and code search. At launch, the company reported results on SentEval linear-probe classification, BEIR search benchmarks, and CodeSearchNet that outperformed prior methods, with a 20% relative improvement in code search.

## Practical use

Readers can learn the specific model families supported by the endpoint, applicable use cases (clustering, regression, anomaly detection, visualization, document retrieval, and finding code from natural language), and how cosine similarity comparison works, helping them evaluate whether to adopt embeddings in their applications.

## Evidence and limitations

The benchmark results are official self-reported figures from launch time (SentEval, BEIR, CodeSearchNet), and the product and model names reflect that era; the post does not give full metric details for each benchmark. Customer examples (JetBrains, FineTune, Fabius) are reported by the users themselves.

[Source](https://openai.com/index/introducing-text-and-code-embeddings)
