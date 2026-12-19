# Learning to Reason with LLMs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-12

The blog introduces OpenAI o1, trained with large-scale reinforcement learning to produce an internal chain of thought before answering. OpenAI reports that o1 reaches the 89th percentile on Codeforces competitive programming, solves on average 74% of problems in a single sample of AIME 2024, and exceeds hired PhD-level expert performance on GPQA diamond. Performance improves smoothly with increased training-time and test-time compute.

## Practical use

Useful for understanding the evaluation gap between reasoning models and GPT-4o, the chain-of-thought reinforcement learning training approach, and the IOI coding evaluation based on test-time selection strategies—suitable as a reference for comparing model reasoning ability and designing safety evaluations.

## Evidence and limitations

The figures are OpenAI's self-reported evaluation results; o1-preview is an early version released in September 2024 that OpenAI has announced it will retire from the API. The PhD comparison covers only part of the GPQA questions and does not mean o1 comprehensively exceeds PhD capabilities; o1 underperforms GPT-4o on some natural-language tasks, and the raw chain of thought is not shown to users, only a summary.

[Source](https://openai.com/index/learning-to-reason-with-llms)
