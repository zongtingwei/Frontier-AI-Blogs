# New and Improved Embedding Model

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-15

The article introduces text-embedding-ada-002, a single model that consolidates the previous five models for text search, text similarity, and code search. OpenAI reports that it outperforms the older models on search and sentence similarity tasks while performing comparably on text classification. Context length increased from 2048 to 8192 tokens, embedding dimension dropped to 1536, and pricing is 99.8% lower than the older Davinci model, aiming to simplify integration and reduce costs for long-document and vector-database applications.

## Practical use

Useful for understanding how a unified embedding representation simplifies retrieval systems, and how context length, embedding dimension, and pricing affect engineering choices.

## Evidence and limitations

The model did not outperform text-similarity-davinci-001 on the SentEval linear-probe classification benchmark. Performance and pricing figures are as reported at the time, and specific classification tasks still require comparative validation.

[Source](https://openai.com/index/new-and-improved-embedding-model)
