# Gemini 3 Flash: Reasoning Performance, Development Uses, and API Costs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-17

The blog introduced Gemini 3 Flash for multimodal, coding, and agent tasks, with Google reporting 90.4% on GPQA Diamond, 33.7% on HLE without tools, and 78% on SWE-bench Verified. Citing Artificial Analysis, the article described it as three times faster than 2.5 Pro; prices at the time were $0.50 per million input tokens and $3 per million output tokens, with audio input priced at $1 per million tokens. The model also supported processing visual inputs through code execution, with examples covering game generation, deepfake analysis, and document analysis.

## Practical use

It offers a reference for comparing reasoning and coding capabilities against API costs; context caching and the Batch API can be assessed for repeated-context and asynchronous workloads, respectively.

## Evidence and limitations

Benchmark scores do not establish results for a particular business application. The threefold speed claim came from the cited benchmark, while Resemble AI's fourfold improvement in multimodal analysis was a customer case study. The 90% caching cost reduction required repeated token use above certain thresholds, and the Batch API's 50% savings applied to asynchronous processing. Prices and access channels describe the situation at publication.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-flash)
