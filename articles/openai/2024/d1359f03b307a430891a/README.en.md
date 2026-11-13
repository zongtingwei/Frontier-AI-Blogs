# Learning to reason with LLMs

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-12

OpenAI's o1 is trained with large-scale reinforcement learning and can reason internally before answering, with performance improving as both training and test-time compute increase. Official evaluations show o1 outperforming GPT-4o on math, coding, and science QA, with roughly 74% on AIME in a single pass, improvable via multi-sample consensus and reranking; the article also discusses reasoning's role in safety behavior and the decision to show users only reasoning summaries.

## Practical use

Helps readers understand test-time compute scaling and distinguish single-pass, multi-sample selection, and specialized coding-training effects when comparing models.

## Evidence and limitations

Most o1 results use the maximal test-time compute setting and cannot be compared directly at arbitrary cost conditions; GPQA performance does not mean across-the-board superiority over PhDs, and the specialized IOI model is not the general o1. The original page notes related models have been retired or deprecated.

[Source](https://openai.com/index/learning-to-reason-with-llms)
