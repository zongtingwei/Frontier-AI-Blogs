# FACTS Benchmark Suite: Systematically Evaluating LLM Factuality

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-09

The blog introduces the FACTS Benchmark Suite, released by Google with Kaggle, extending the original FACTS Grounding benchmark with three additional factuality benchmarks: Parametric (factoid questions without tools), Search (retrieval and synthesis using a shared web search tool), and Multimodal (factually answering image-based prompts), plus an updated Grounding v2. The benchmarks comprise 3,513 public examples with additional private held-out sets, and the FACTS Score is the average accuracy across the four benchmarks on both sets, managed by Kaggle on a public leaderboard. Gemini 3 Pro leads overall at 68.8%, and all evaluated models scored below 70%.

## Practical use

Useful for comparing leading LLMs across parametric knowledge, search-augmented, multimodal, and grounding factuality tasks; public sets are available on Kaggle for reproduction and follow-up research.

## Evidence and limitations

The benchmarks focus on Wikipedia-answerable factoid and short-form questions, and leaderboard results reflect the release time; private sets are managed by Kaggle, with methodology details in the official tech report.

[Source](https://deepmind.google/blog/facts-benchmark-suite-systematically-evaluating-the-factuality-of-large-language-models)
