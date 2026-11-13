# Forecasting rare language model behaviors

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-25

The article presents a method for extrapolating large-scale query risks from limited evaluations: first estimate the probability of prompts eliciting harmful responses, then use a power-law relationship between the high-risk tail and query count to predict worst-case risk at larger scales. The research reports that in dangerous-information tests, 86% of predictions fell within one order of magnitude of measured risk; it also shows lower prediction error on multiple-choice mismatched-behavior tasks and usefulness for allocating automated red-teaming budgets.

## Practical use

Provides research guidance for pre-deployment assessment of rare risks and for budgeting red-teaming compute, addressing the problem that limited-sample testing easily misses low-probability behaviors.

## Evidence and limitations

Results depend on the tested scenarios and the extrapolation law; an order-of-magnitude error margin remains wide, and multiple-choice behavioral preferences cannot be equated to real agent actions or catastrophe probabilities.

[Source](https://www.anthropic.com/research/forecasting-rare-behaviors)
