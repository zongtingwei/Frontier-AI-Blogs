# Generalizing an LLM from 8K to 1M Context using Qwen-Agent

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-06

The blog presents Qwen-Agent, a layered agent that uses an 8K-context model to process documents of up to about 1M tokens. Level 1 extracts keywords and retrieves chunks with BM25, Level 2 reads 512-token chunks in parallel before retrieving relevant context, and Level 3 wraps Level 2 as a tool for sub-question decomposition and multi-hop reasoning. On the 256K NeedleBench and LV-Eval tasks, the blog compares a 32k-Model, 4k-RAG, and 4k-Agent, reporting that 4k-Agent generally outperformed the other two as documents grew longer. It also functioned in a 1M-token single-needle pressure test.

## Practical use

The approach can support long-document question answering, cross-section evidence retrieval, multi-hop decomposition, and generation or filtering of long-context fine-tuning data. Qwen-Agent provides implementations of the described RAG and agent methods.

## Evidence and limitations

The blog states that the 1M-token experiment was only a single-needle pressure test and that reliable quantitative benchmarks for real-world 1M-token use were still missing. The reported advantage of 4k-Agent depends on the specified model, retrieval strategy, and evaluation setup, and later data-synthesis and model-training details were not yet disclosed.

[Source](https://qwenlm.github.io/blog/qwen-agent-2405)
