# Scaling Laws for Neural Language Models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-01-23

Measuring language model performance by cross-entropy loss, the research finds empirical power-law relationships between loss and model size, dataset size, and training compute, with some trends spanning more than seven orders of magnitude. Within broad ranges, architectural details such as width and depth matter little, and overfitting and training speed follow simple relations. From these laws, compute-efficient training at fixed budgets favors larger models, relatively modest data, and stopping before full convergence.

## Practical use

A research reference for understanding trade-offs among model size, data, and compute, and for planning training scale and stopping points under fixed budgets.

## Evidence and limitations

Only an abstract is provided, with no fitted equations, experimental configurations, or applicability boundaries; conclusions apply to cross-entropy and the studied range and do not directly generalize to all task-quality metrics.

[Source](https://openai.com/index/scaling-laws-for-neural-language-models)
