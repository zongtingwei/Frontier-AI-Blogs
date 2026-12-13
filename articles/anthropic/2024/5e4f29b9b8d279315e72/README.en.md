# A statistical approach to model evaluations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-19

Anthropic released the paper "Adding Error Bars to Evals," addressing whether benchmark score differences between two models are real, with five statistical recommendations: report the standard error of the mean via the central limit theorem, use clustered standard errors for correlated questions, reduce within-question variance through repeated sampling or next-token probabilities, use paired-difference analysis instead of two-sample tests, and use power analysis to determine the required number of questions. The blog notes that ignoring question clustering can underestimate standard errors by more than threefold, and that question-level score correlations between frontier models reach 0.3 to 0.7, making paired analysis a "free" variance-reduction technique.

## Practical use

Offers AI researchers a directly applicable reporting standard for evaluations: computing confidence intervals, choosing the correct standard error formula, and judging whether the number of evaluation questions is sufficient to detect expected differences; it can also be used to assess the design size of new evaluations.

## Evidence and limitations

The recommendations rest on statistical theory and the paper's example analyses and apply to question-averaged scoring evaluations; the blog gives no concrete model evaluation numbers, and practice requires adapting methods to the evaluation's structure, such as how questions are clustered.

[Source](https://www.anthropic.com/research/statistical-approach-to-model-evals)
