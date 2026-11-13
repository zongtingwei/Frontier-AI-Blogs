# BrowseComp: a benchmark for browsing agents

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-10

The post introduces BrowseComp, an open-source benchmark of 1,266 questions with short, easily verifiable answers that are hard to locate, testing agents' ability to find cross-site clues, adjust search strategies, and reason persistently. In official evaluation, Deep Research scored 51.5% accuracy versus 1.9% for GPT-4o with browsing enabled, and more inference compute plus multiple samples also improved results; the design emphasizes hard-to-find, easy-to-verify questions, deliberately excluding open-ended long answers and ambiguity handling.

## Practical use

Useful for designing hard-retrieval evaluations for browsing agents, comparing search strategies, compute budgets, and answer-selection methods, and for borrowing the short-answer plus verifiable-evidence question format.

## Evidence and limitations

The benchmark does not represent everyday open-ended queries, and generalization is unclear. Deep Research was specifically trained to improve on such tasks, which must be considered in model comparisons.

[Source](https://openai.com/index/browsecomp)
