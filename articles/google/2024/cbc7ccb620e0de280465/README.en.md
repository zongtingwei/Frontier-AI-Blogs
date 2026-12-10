# DataGemma: Using real-world data to address AI hallucinations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-12

DataGemma, released in 2024, comprises the first open models designed to connect LLMs with extensive real-world data, linking Gemma 2 to Google's Data Commons knowledge graph, which contains over 240 billion data points from sources including the UN, WHO, and CDC, in order to reduce hallucinations. It uses two methods: RIG (retrieval-interleaved generation, which identifies statistical claims and verifies them against Data Commons) and RAG (retrieving relevant context before generation using Gemini 1.5 Pro's long context). Officially reported preliminary results indicate improved accuracy on numerical facts.

## Practical use

Helps researchers and developers understand two concrete approaches to grounding LLM outputs in public statistical data, serving as a reference for building fact-checking applications.

## Evidence and limitations

The results are preliminary, officially self-reported findings, and the blog provides no specific quantitative metrics. As of December 2026, the hosted endpoint and Colab notebooks have been retired, with Google recommending the Data Commons MCP Server instead.

[Source](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm)
