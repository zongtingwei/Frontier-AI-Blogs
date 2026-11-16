# Gemini API File Search Adds Multimodal Retrieval, Metadata Filtering, and Page Citations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-05

The blog introduced multimodal extensions to Gemini API File Search: Gemini Embedding 2 processed images and text together, enabling applications to retrieve visual content from natural-language descriptions. Custom key-value metadata allowed queries to narrow their scope by attributes such as department or status, while page citations recorded the original page numbers associated with indexed information to help verify answer sources. The article also provided a Python example for creating a multimodal file store, uploading an image, and invoking the retrieval tool.

## Practical use

This provides a reference for designing mixed image-and-text knowledge bases: locate visual materials through semantic retrieval, constrain searches with metadata, and connect answers to sources that people can inspect through page numbers.

## Evidence and limitations

Claims about accuracy, latency, and context savings mainly came from customer testimonials without a shared benchmark or complete test conditions. A customer’s claim of eliminating hallucinations should not be treated as a system guarantee, and page citations do not establish that an answer has been verified.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/expanded-gemini-api-file-search-multimodal-rag)
