---
article_id: d3cbea351a466319618c
source_content_hash: d4cbc8c1deb8a693fd752c376d0dcd01e7650e544c3a0405aeb1a78b0c4bda71
source_summary_hash: 9f42f16f2d77376b503675b4a090b0e8c5f4b5fe16238aa705f90e4a767dc14a
generated_at: '2026-11-13T10:53:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: contrastive pre-training on unsupervised data at scale leads to high
  quality vector representations of text and code.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:57+00:00'
  input_hash: b9a5b4061a78e19c5b05062e84d9d2ae83d1398ce8e0b83e4510acf0269dacd6
---

# Text and Code Embeddings by Contrastive Pre-Training

The report shows that large-scale unsupervised contrastive pre-training yields text vectors useful for classification and semantic search, and that text–code pairs can train models for code search. The best unsupervised text model improved average accuracy on seven linear-probe classification tasks by 4% over the previous best unsupervised model and 1.8% over the previous best supervised model; the summary also reports gains on three semantic search benchmarks and on code search.

## Practical use

It serves as a methodological reference for researchers wanting to reuse a single vector representation across classification, similarity computation, and retrieval, and demonstrates cross-task evaluation.

## Evidence and limitations

The results are benchmark improvements relative to existing baselines, not absolute percentage-point gains or guarantees for arbitrary applications; the summary omits full training configurations and per-task absolute scores.

[Source](https://openai.com/index/text-and-code-embeddings-by-contrastive-pre-training)
