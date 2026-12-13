# Forecasting Rare Language Model Behaviors with Power-Law Extrapolation

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-25

Anthropic's Alignment Science team proposes predicting rare dangerous model behaviors via power-law relationships: they measure the probability of harmful responses under different prompts and find a power law between the number of queries and the highest log risk probability, allowing extrapolation from few queries (e.g., 900) to worst-case risk at hundreds of thousands of queries. In validation, when extrapolating from 900 to 90,000 queries, 86% of predictions fell within one order of magnitude of true risk; for selecting the worst-case query risk, mean absolute error was 0.05, 2.5x better than the baseline's 0.12. Applied to compute allocation in automated red-teaming, it chose the optimal model in 79% of cases.

## Practical use

Offers a method for pre-deployment safety evaluation: when dangerous behavior is too rare to catch in standard evaluations, power laws can estimate risk at larger scales from small tests and guide compute-allocation decisions between model scale and query counts in red-teaming.

## Evidence and limitations

Results are based on experimental settings in the paper (harmful information provision, multiple-choice-style misbehavior tests, automated red-team simulations), and prediction accuracy is limited (some errors exceed an order of magnitude). Both the blog and paper note the method is immature and cannot replace direct verification of rare risks.

[Source](https://www.anthropic.com/research/forecasting-rare-behaviors)
