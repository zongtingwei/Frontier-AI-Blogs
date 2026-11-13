# Introducing Contextual Retrieval

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

Contextual Retrieval has a model generate chunk-specific context of typically 50-100 tokens by reference to the full document, before building vector and BM25 indexes, mitigating lost context from chunking. In official experiments measuring retrieval failure as 1 minus recall@20, combining both contextual indexes reduced failure from 5.7% to 2.9%, and adding reranking brought it to 1.9%. The article also discusses prompt caching, chunking choices, and cost-latency trade-offs.

## Practical use

Provides a reusable preprocessing scheme and ablation-comparison approach for knowledge-base RAG, suited to diagnosing retrieval failures caused by missing company, time, or term references.

## Evidence and limitations

The numbers apply to specific data domains, embedding configurations, and top-20 retrieval settings, and do not equate to improved final answer accuracy; chunking, prompting, reranking quantities, and actual costs still need evaluation in target scenarios.

[Source](https://www.anthropic.com/research/contextual-retrieval)
