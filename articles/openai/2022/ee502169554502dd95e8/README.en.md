# Introducing text and code embeddings

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-25

OpenAI announced a new /embeddings endpoint in its API, releasing three model families: text similarity (text-similarity-{ada,babbage,curie,davinci}-001), text search (text-search-{ada,babbage,curie,davinci}-{query,doc}-001), and code search (code-search-{ada,babbage}-{code,text}-001). Embeddings map text or code into a high-dimensional space, where semantic similarity is compared via dot product (cosine similarity), enabling clustering, classification, information retrieval, and code search. At launch, the company reported results on SentEval linear-probe classification, BEIR search benchmarks, and CodeSearchNet that outperformed prior methods, with a 20% relative improvement in code search.

## Practical use

Readers can learn the specific model families supported by the endpoint, applicable use cases (clustering, regression, anomaly detection, visualization, document retrieval, and finding code from natural language), and how cosine similarity comparison works, helping them evaluate whether to adopt embeddings in their applications.

## Evidence and limitations

The benchmark results are official self-reported figures from launch time (SentEval, BEIR, CodeSearchNet), and the product and model names reflect that era; the post does not give full metric details for each benchmark. Customer examples (JetBrains, FineTune, Fabius) are reported by the users themselves.

[Source](https://openai.com/index/introducing-text-and-code-embeddings)
