# Gemini API introduces the managed File Search retrieval tool

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-06

The blog introduces File Search, a managed RAG tool built into the Gemini API that automatically handles file storage, chunking, embeddings, and retrieval context injection, returning answers with source citations through generateContent and supporting formats such as PDF and DOCX. At the time, storage and query-time embedding generation were free, while initial indexing was billed at the applicable embedding model rate, listed as $0.15 per million tokens; early user Beam reported combining results from parallel searches across corpora in under two seconds.

## Practical use

It provides an integration reference for document question answering, internal knowledge assistants, and content retrieval; the code demonstrates creating a search store, uploading a file, calling the model, and reading source metadata.

## Evidence and limitations

The sub-two-second result aggregation comes from Beam’s early usage feedback, with no standardized test conditions or independent evaluation provided; accuracy improvements are not quantified, and the pricing reflects the announcement period.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/file-search-gemini-api)
