# DataGemma: Grounding LLMs in Real-World Statistical Data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-12

Google introduced DataGemma as the first open models connecting Gemma with Data Commons, a public knowledge graph containing statistical information from organizations including the UN and WHO. RIG enabled Gemma 2 to query Data Commons and fact-check statistical claims during generation, while RAG used Gemini 1.5 Pro's long context window to retrieve relevant material before generation. Google reported encouraging preliminary accuracy gains for numerical facts, while noting that research, rigorous testing, and later integration were still ongoing.

## Practical use

Researchers and developers could use the released models and RIG and RAG quickstart notebooks to examine retrieval, citation, and fact-checking workflows for statistical question answering.

## Evidence and limitations

The findings were preliminary and Google-reported, and the post supplied no detailed evaluation metrics. They concerned numerical facts grounded in Data Commons rather than all forms of hallucination; subsequent integration was planned as a phased, limited-access rollout.

[Source](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm)
