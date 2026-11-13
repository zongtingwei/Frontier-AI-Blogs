---
article_id: b852890527f356530b6c
source_content_hash: 985d7355b01afd9754f234c2e19d31abb44c4ae96ce0798ee39f60cb5f5e2734
source_summary_hash: f20a6b84c1cf62a6f1a034481c1edc6b8e68f844e0ec94a519ce913eb70492f5
generated_at: '2026-11-13T10:50:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Contextual Retrieval solves this problem by prepending chunk-specific
  explanatory context to each chunk before embedding
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: 0ac640c9a615ac7704f2f7bbee673c8f5e1c5b098fcd2a89906ee4f1672c5e1d
---

# Introducing Contextual Retrieval

Contextual Retrieval has a model generate chunk-specific context of typically 50-100 tokens by reference to the full document, before building vector and BM25 indexes, mitigating lost context from chunking. In official experiments measuring retrieval failure as 1 minus recall@20, combining both contextual indexes reduced failure from 5.7% to 2.9%, and adding reranking brought it to 1.9%. The article also discusses prompt caching, chunking choices, and cost-latency trade-offs.

## Practical use

Provides a reusable preprocessing scheme and ablation-comparison approach for knowledge-base RAG, suited to diagnosing retrieval failures caused by missing company, time, or term references.

## Evidence and limitations

The numbers apply to specific data domains, embedding configurations, and top-20 retrieval settings, and do not equate to improved final answer accuracy; chunking, prompting, reranking quantities, and actual costs still need evaluation in target scenarios.

[Source](https://www.anthropic.com/research/contextual-retrieval)
