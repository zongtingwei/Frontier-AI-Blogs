---
article_id: aa0466963d7a78244dec
source_content_hash: 927a342a3c408d6fa8f4fbc6ded93ba318ba8dab42c13ef566a242feb3503bb9
source_summary_hash: 3b5ea7dddf6fe24fdc551aca4acf6eda5dc6670a402a8de5110d78eee422dc32
generated_at: '2026-12-18T02:48:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The new model, `text-embedding-ada-002`, replaces five separate models
  for text search, text similarity, and code search
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:52+00:00'
  input_hash: e6b5cb2a28c4b242543e29d2bb49d24d12cf63ec0d066e88a4b321f8d69e17a5
---

# New and improved embedding model

OpenAI released text-embedding-ada-002, merging five models (text-similarity, text-search-query, text-search-doc, code-search-text, and code-search-code) into one. The blog reports it outperforms the older models on text search, code search, and sentence similarity tasks, with context length increased from 2048 to 8192, an embedding dimension of 1536, and pricing 99.8% lower than Davinci.

## Practical use

Useful when choosing an embedding model for text search, sentence similarity, or code search, as it allows comparison of performance, context length, dimension, and price against the older models; includes a two-line Python example calling the /embeddings endpoint, plus case studies such as Kalendar AI (reducing wasted outreach by 40–56% across 340 million user profiles) and Notion search.

## Evidence and limitations

The blog's evaluations are official, self-reported results based on datasets from the earlier embeddings paper; the model does not exceed text-similarity-davinci-001 on SentEval linear probing classification benchmarks, and for tasks requiring training a linear classification layer on embeddings, OpenAI recommends testing both models and comparing. The blog reflects conditions at the time and does not represent the current state.

[Source](https://openai.com/index/new-and-improved-embedding-model)
