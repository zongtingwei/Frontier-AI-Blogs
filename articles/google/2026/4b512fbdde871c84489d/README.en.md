# EmbeddingGemma for Biomedicine for Local Multimodal Retrieval

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

The post introduces an open lightweight model based on Gemma 4 that maps medical images, clinical text, and single-cell gene expression into a shared 768-dimensional space for local retrieval, classification, clustering, and RAG with MedGemma 2. Its text-only and text-and-image encoders have 270 million and 440 million parameters respectively and support 8,192 tokens; the official model card reports better baseline performance on 32 of 33 primary benchmarks, while synthetic longitudinal-record question answering reached 95.0% accuracy using the top five retrieved records, close to the 97.4% obtained by directly supplying all relevant records.

## Practical use

Health AI developers can use it for private retrieval, similar-case search, and traceable RAG on hospital servers, workstations, or offline devices, with multiple open deployment tools and examples.

## Evidence and limitations

The benchmark and RAG results come from the official model card and synthetic question-answering evaluations, not wet-lab, clinical-effectiveness, or patient-outcome validation. The four demonstrations are illustrative rather than finished or approved products, and deployment remains subject to usage terms and local task validation.

[Source](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed)
