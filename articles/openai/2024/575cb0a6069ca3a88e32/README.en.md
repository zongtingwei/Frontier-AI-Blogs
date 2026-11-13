# Finding GPT-4's Mistakes with GPT-4

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-27

The article describes CriticGPT, a GPT-4-based model trained to critique code answers and help humans find errors, trained on data with human-inserted defects and corresponding feedback. In OpenAI's experiments, critiques from human-model collaboration were preferred over purely human critiques in over 60% of comparisons, and for naturally occurring defects, CriticGPT's critiques were preferred over ChatGPT's 63% of the time. The work also uses inference-time search to tune the trade-off between catching problems and producing hallucinations.

## Practical use

It offers a reference for designing assistive critique tools for RLHF annotation and code review, especially for comparing the quality of purely human, purely model, and human-model collaborative critiques.

## Evidence and limitations

Preference ratios are not defect-detection accuracy; experiments mainly covered short answers and locally identifiable errors, the model still hallucinates and can mislead annotators, and reliable oversight of complex tasks remains unsolved.

[Source](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)
