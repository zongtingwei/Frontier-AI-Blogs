# Better Language Models and Their Implications

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-02-14

This blog introduces GPT-2, a 1.5-billion-parameter language model trained by OpenAI solely to predict the next word on 40GB of web text. It generates coherent paragraphs, achieved state-of-the-art results on several language modeling benchmarks at the time, and showed early zero-shot capability on question answering, reading comprehension, translation, and summarization. Concerned about malicious use, OpenAI initially released only smaller versions, announced a staged release plan (345M released in the May 2019 update; 762M and 1.5B shared only with safety-aligned partners), and published a dataset of roughly 250,000 model output samples for detection research.

## Practical use

Useful for early zero-shot benchmark results (e.g., Winograd Schema 70.70%, LAMBADA perplexity 8.6), the reasoning behind the staged release policy, and the GPT-2 output dataset for detection and bias research.

## Evidence and limitations

Benchmark scores are officially reported figures from the time; zero-shot QA and translation ran without fine-tuning but lagged dedicated systems' best results. Generated samples were hand-picked and showed repetition, world-modeling errors (e.g., underwater fire), abrupt topic shifts, and weaker performance on highly technical content versus frequently occurring topics.

[Source](https://openai.com/index/better-language-models)
