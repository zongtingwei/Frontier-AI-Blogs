# Scaling laws for reward model overoptimization

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-10-19

The study uses a fixed "gold-standard" reward model in place of humans to provide labels, trains a proxy reward model, and examines how the gold-standard score changes as RL and best-of-n sampling continue optimizing the proxy score. It finds the two optimization methods follow different functional forms whose coefficients vary smoothly with reward model parameter count; the study also analyzes the effects of data size, policy size, and KL penalty to quantify proxy-objective overoptimization.

## Practical use

Provides experimental reference for comparing reward optimization methods and studying the relationship between optimization strength and proxy distortion.

## Evidence and limitations

The experiments simulate true preferences with model scores and cannot be equated directly with human evaluation or actual alignment; the summary does not provide specific functions, coefficients, or the full experimental scope.

[Source](https://openai.com/index/scaling-laws-for-reward-model-overoptimization)
