# Prediction and control with temporal segment models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-12

The proposed method learns dynamics of complex nonlinear systems over temporal segments of states and actions, predicting distributions of future state trajectories from past states, past actions, and planned future actions, while learning a latent prior over action trajectories. It combines convolutional autoregressive models with variational autoencoders to represent uncertainty and the effects of contact, sensor noise, and actuation delay. The authors report long-horizon prediction capability and apply the model to differentiable trajectory optimization and model-based policy optimization.

## Practical use

Offers a modeling reference for research requiring long-horizon prediction and control, especially for jointly representing future trajectories, uncertainty, and action priors.

## Evidence and limitations

Only an abstract is available, with no specific systems, prediction errors, sample-efficiency numbers, or concrete experiments, so actual control performance and applicability boundaries cannot be assessed.

[Source](https://openai.com/index/prediction-and-control-with-temporal-segment-models)
