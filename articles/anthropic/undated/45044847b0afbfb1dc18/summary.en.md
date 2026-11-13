---
article_id: 45044847b0afbfb1dc18
source_content_hash: 516d2db1fbfebc861cf8a4df8b74123d2deb3eaee1c8c0b33384be04583e69d3
source_summary_hash: 6fca620e233f382763a719c8864b4acb63dbd6683229198d268b8ff9aa691a8b
generated_at: '2026-11-13T15:31:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Here is a breakdown of results across datasets, embedding providers,
  choice of top-k, use of
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 7f1c3007506d354f3bb7b85de908246006671990ca12e7f4dea12068464aaf30
---

# Contextual Retrieval Appendix II: Complete Breakdown of Experimental Results

Appendix II provides a full breakdown of Contextual Retrieval results across datasets, embedding providers, top-k settings (5/10/20), and configurations with or without BM25, contextual retrieval, and reranking, using 1 minus recall@20/@10/@5 and NDCG. Evaluation examples cover codebases, including Log4cxx's BasicConfigurator default layout; ambiguously worded codebase questions; fiction, including the signature of the mysterious MH in Sherlock fan fiction; mathematics papers, including White's theorem on the injectivity radius and fundamental group rank of closed hyperbolic 3-manifolds; and arXiv papers, including a Penn Treebank clustering experiment with 20 models at each noise level σ ∈ {0.05, 0.1, 0.15, 0.2}, totaling 80 models. Each example includes a query, reference answer, golden chunk, and contextual description used for contextual retrieval, illustrating differences in retrieval difficulty across domains.

## Practical use

The appendix clarifies the evaluation datasets, metric definitions (1 minus recall@k and NDCG), and sample formats, supporting replication and comparison of retrieval experiment designs. It also provides examples of golden chunks and contextual annotations for code, fiction, and research papers.

## Evidence and limitations

This is an appendix of result tables and examples; its prose does not provide specific numerical conclusions, which require consulting the figures and tables in the original PDF. Results depend on the evaluation datasets and embedding-provider configurations used at the time, vary by dataset and top-k setting, and cannot be directly generalized to other corpora or systems.

[Source](https://www-cdn.anthropic.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf)
