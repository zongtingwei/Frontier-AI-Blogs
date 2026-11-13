# Studying large language model generalization with influence functions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-08

This research summary describes scaling influence functions, using the EK-FAC approximation, to language models with up to 52 billion parameters, to estimate how adding a training sequence would change parameters and outputs. Experiments report that its inverse-Hessian vector product computation is orders of magnitude faster than traditional estimation methods while maintaining similar accuracy, with TF-IDF filtering and query batching explored to reduce gradient computation costs. The study examines multiple generalization phenomena and finds that influence decays to nearly zero when key phrase order is flipped.

## Practical use

A methodological reference for training-data attribution and generalization research, particularly on the computational feasibility of influence estimation for large models and its sensitivity to ordering changes.

## Evidence and limitations

Only a summary is provided, lacking full experimental setups, error analysis, and case studies; influence functions are approximate counterfactual estimates and cannot be equated to results from actually adding or removing data and retraining.

[Source](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)
