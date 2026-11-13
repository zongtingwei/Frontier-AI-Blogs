---
article_id: ee502169554502dd95e8
source_content_hash: 4419fe9f858d7b8f68e766f8267837860dad0bb70b4c333fecdcecf892548ed7
source_summary_hash: 8ef37a07e7c638c26333ff5e72cbf2d7adcd24c0239fa8e1b38b90b95a32e45f
generated_at: '2026-11-13T10:50:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The models take either text or code as input and return an embedding
  vector.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 5998655857c19af69b1aec2fc0af51918d1248d328db7aed563f4098286e9889
---

# Introducing text and code embeddings

The article introduces three then-released embedding models—text similarity, text search, and code search—that map text or code into vectors for retrieval, clustering, and classification. OpenAI reports they outperformed prior methods on three standard benchmarks, with code search improving relative performance by 20%. Cases include retrieving astronomy reports, matching textbooks to learning objectives, and labeling customer requests, illustrating applications of vector representations beyond keyword matching.

## Practical use

Helps select embedding use cases for text comparison, document retrieval, and finding code from natural language, and understand the basic workflow of precomputing vectors and comparing similarities.

## Evidence and limitations

Benchmark scores and customer cases are different kinds of evidence; accuracy and efficiency gains in the cases do not guarantee transfer to other data, and the model series and interface descriptions are historical release information.

[Source](https://openai.com/index/introducing-text-and-code-embeddings)
