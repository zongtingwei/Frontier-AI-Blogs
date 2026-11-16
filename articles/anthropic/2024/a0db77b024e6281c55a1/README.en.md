# Evaluating feature steering: A case study in mitigating social biases

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-25

Anthropic ran quantitative feature-steering experiments on Claude 3 Sonnet targeting 29 social-bias-related features, evaluated with BBQ, model-written evals, MMLU, and PubMedQA. Steering factors within a "sweet spot" of (-5,5) did not significantly impair model capability, but off-target effects were observed (e.g., a "gender bias awareness" feature also affected age bias), and "neutrality" and "diverse perspectives" features reduced bias scores across nine social dimensions with little capability loss.

## Practical use

Helps readers understand the quantitative effects, scope, and risks of feature steering as a model behavior intervention, offering empirical reference for interpretability research and safety evaluation design; lessons and future directions (SAE scale, circuit research, multiplicative/conditional steering) are useful for follow-up experiment design.

## Evidence and limitations

Findings rest on a 34M-parameter SAE, static multiple-choice evaluations, and noise estimates from 10 samples per question, with only 29 of millions of features tested; feature labels were auto-generated and may be inaccurate, and the comparison with prompt engineering was preliminary—results should not be extrapolated directly to other models or deployment settings.

[Source](https://www.anthropic.com/research/evaluating-feature-steering)
