# Why language models hallucinate

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-05

The article explains hallucinations through statistical learning and evaluation incentives: pretraining struggles to infer low-frequency arbitrary facts from language patterns alone, while accuracy-only scoring rewards guessing under uncertainty. Using SimpleQA, it shows higher accuracy can come with more errors, and argues evaluations should separately credit correct answers, penalize confident errors, and reward appropriately expressed uncertainty, calling for changes to mainstream benchmark rules.

## Practical use

Provides a reference for designing factuality evaluations: track error and abstention rates alongside accuracy, so score gains from more guessing are not mistaken for improved reliability.

## Evidence and limitations

This is a blog interpretation of related research without full proofs or experimental details. The SimpleQA comparison is a specific benchmark that may not generalize; changing scoring incentives is a proposal, not a validated way to eliminate hallucinations.

[Source](https://openai.com/index/why-language-models-hallucinate)
