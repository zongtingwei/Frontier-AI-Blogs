# New and improved embedding model

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-15

OpenAI released text-embedding-ada-002, merging five models (text-similarity, text-search-query, text-search-doc, code-search-text, and code-search-code) into one. The blog reports it outperforms the older models on text search, code search, and sentence similarity tasks, with context length increased from 2048 to 8192, an embedding dimension of 1536, and pricing 99.8% lower than Davinci.

## Practical use

Useful when choosing an embedding model for text search, sentence similarity, or code search, as it allows comparison of performance, context length, dimension, and price against the older models; includes a two-line Python example calling the /embeddings endpoint, plus case studies such as Kalendar AI (reducing wasted outreach by 40–56% across 340 million user profiles) and Notion search.

## Evidence and limitations

The blog's evaluations are official, self-reported results based on datasets from the earlier embeddings paper; the model does not exceed text-similarity-davinci-001 on SentEval linear probing classification benchmarks, and for tasks requiring training a linear classification layer on embeddings, OpenAI recommends testing both models and comparing. The blog reflects conditions at the time and does not represent the current state.

[Source](https://openai.com/index/new-and-improved-embedding-model)
