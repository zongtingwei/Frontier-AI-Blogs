# Why language models hallucinate

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-05

An OpenAI research paper argues that language models hallucinate because standard training and evaluation procedures reward guessing over acknowledging uncertainty. Benchmarks scored only on accuracy encourage guessing: in SimpleQA, OpenAI o4-mini scored 24% accuracy with a 75% error rate, while gpt-5-thinking-mini scored 22% accuracy with a 52% abstention rate and only a 26% error rate. The paper also traces hallucinations to next-token pretraining: regular patterns like spelling fade with scale, but arbitrary low-frequency facts such as pet birthdays cannot be predicted from patterns.

## Practical use

Helps readers understand the statistical mechanisms and evaluation-incentive problems behind hallucinations, and can inform benchmark scoring that penalizes confident errors and gives partial credit for appropriate expressions of uncertainty. It also clarifies common misconceptions, such as the ideas that hallucinations are inevitable or that raising accuracy alone would eliminate them.

## Evidence and limitations

The main claims come from OpenAI's research paper and official analysis, offering mechanistic explanation and evaluation-design suggestions whose effects depend on whether mainstream benchmark scoring is actually reformed. The SimpleQA figures are officially reported model comparisons and do not represent performance across all benchmarks or real-world usage.

[Source](https://openai.com/index/why-language-models-hallucinate)
