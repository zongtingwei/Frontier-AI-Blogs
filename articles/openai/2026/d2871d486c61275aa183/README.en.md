# V7 cuts costs 78% while boosting accuracy with GPT-5.6 Luna

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-21

The article describes how V7 Go extracts entities, relations, and cited facts from enterprise documents to build a Context Graph, then routes tasks to different models by complexity. V7 reports GPT-5.6 Luna cuts per-document costs by 78% versus GPT-5.4 mini, with the page also listing an 11.6 percentage-point accuracy improvement; on the hardest graph query tests, GPT-6 Astra scored 89% versus GPT-5.6 Sol's 78%.

## Practical use

Provides an architecture reference for document-intensive enterprise agents: a traceable graph structure for long-term context, RAG for supplementary retrieval, and per-task model selection across extraction, reasoning, and tool calling.

## Evidence and limitations

Metrics come mainly from V7's own tests and customer cases, without disclosed test sets or full methodology; accuracy figures correspond to different tasks (graph queries, extraction, or workflows) and cannot be mixed. The comparison basis for the 11.6-point improvement is not detailed, and it cannot be attributed to any single architectural change.

[Source](https://openai.com/index/v7)
