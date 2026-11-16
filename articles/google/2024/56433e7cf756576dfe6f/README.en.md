# What Is a Long Context Window? Gemini 1.5 Pro Capacity and Applications

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-02-16

The blog explains that a context window measures how many tokens a model can process at once; a larger window accommodates more text, images, audio, code, and video. Gemini previously supported 32,000 tokens, while 1.5 Pro had a standard 128,000-token window at the time and offered a million-token window in private preview to a limited group of developers and enterprise customers; Google also reported internal research tests reaching 10 million tokens. The team presented examples of generating documentation for an entire codebase, answering questions about a 45-minute film, and translating into Kalamang after receiving a grammar manual and example sentences.

## Practical use

The article helps explain the relationship between context capacity and input size and provides reference examples for designing long-document summarization, whole-codebase analysis, video question answering, and translation tasks that rely on reference materials supplied in the prompt.

## Evidence and limitations

The examples come from the official team's account, and the article provides no systematic evaluation data. Kalamang translation depended on the supplied grammar manual and example sentences and does not mean the model already knew the language. The million-token window was available only in private preview at the time, required substantial computation, and still needed latency improvements; the 10-million-token result was an internal research test, not a released product capability.

[Source](https://blog.google/innovation-and-ai/products/long-context-window-ai-models)
