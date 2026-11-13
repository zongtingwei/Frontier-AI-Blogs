# A Statistical Approach to Model Evaluations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-19

The article asks whether score differences reflect real capability or question sampling and response randomness, and offers five statistical recommendations: report standard errors, cluster correlated questions, reduce within-question variance, analyze paired differences, and run power analyses. For chain-of-thought evals, it suggests repeated sampling with per-question means computed first; model comparisons should use paired analysis over shared questions. Ignoring question clustering can materially underestimate uncertainty and lead to mistaken judgments of model differences.

## Practical use

Guides adding confidence intervals to eval reports, using question-level paired comparisons, and sizing question counts and repeated-sampling budgets against target effect sizes.

## Evidence and limitations

Statistical inference depends on sampling distributions, correlation structure, and related assumptions; precise estimates on identically distributed questions do not capture full real-world capability, and statistics cannot resolve all evaluation validity problems.

[Source](https://www.anthropic.com/research/statistical-approach-to-model-evals)
