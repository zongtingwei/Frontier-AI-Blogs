# Evaluating feature steering: A case study in mitigating social biases

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-25

Anthropic ran quantitative steering experiments on 29 social-bias-related features in Claude 3 Sonnet, using BBQ and model-written evals to measure bias changes and MMLU and PubMedQA to measure capability loss. They found a 'sweet spot' of steering factors from -5 to 5 where steering generally does not harm capabilities; steering can shift bias scores directionally (e.g., positively steering the 'Multiple perspectives' feature lowered overall BBQ bias scores by about 3%), but also produces offset effects (e.g., the 'Gender bias awareness' feature raised age bias scores by 13%). Positive steering of the 'Neutrality and Impartiality' and 'Multiple Perspectives' features reduced bias scores across nine social dimensions with limited capability loss.

## Practical use

Shows the practical effectiveness boundaries and risks of feature steering, useful for assessing steering-based interpretability interventions and for designing bias-mitigation and evaluation protocols that jointly test capability and bias; the paper's 'Limitations' and 'Future work' sections list known issues such as evaluation noise, coverage, and steering implementation.

## Evidence and limitations

Results rest on a 34M-parameter SAE with only 29 features and 5 evaluations, with limited representativeness; multiple-choice accuracy was estimated via 10 samples per question, which is noisy. Feature activation contexts do not always correspond to behavioral effects (offset effects), steering applies to the whole prompt rather than just model responses, and the preliminary comparison with prompt engineering was not fully validated; these were initial findings, not deployable mitigation techniques.

[Source](https://www.anthropic.com/research/evaluating-feature-steering)
