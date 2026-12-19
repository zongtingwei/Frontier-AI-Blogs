# Introducing IndQA

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-03

The blog introduces IndQA, a benchmark of 2,278 questions covering 12 languages and 10 cultural domains, written by 261 Indian domain experts on topics including architecture, food, history, and religion. Each question includes a native-language prompt, an English translation, a scoring rubric, and an ideal answer, with rubric-based scoring weighted by expert-set criteria. Questions were adversarially filtered so that only those that models including GPT-4o, OpenAI o3, GPT-4.5, and some GPT-5 variants could not pass at the time were kept.

## Practical use

Readers can learn how the benchmark and its scoring mechanism were built, and how rubric-style culturally grounded questions can evaluate models' cultural and reasoning abilities in non-English languages; the research community can use the methodology to create similar benchmarks for under-covered languages or domains.

## Evidence and limitations

The questions are not identical across languages, and IndQA is not a language leaderboard; cross-language scores should not be read as direct comparisons of language ability, and OpenAI states the benchmark is only intended to measure progress within the same model family. Adversarial filtering against OpenAI models may disadvantage fair comparison between OpenAI and external models, and evaluation conclusions at release do not reflect later model performance.

[Source](https://openai.com/index/introducing-indqa)
