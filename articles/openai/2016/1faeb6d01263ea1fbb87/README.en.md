# Weight Normalization: A Simple Reparameterization to Accelerate Training of Deep Neural Networks

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-02-25

The article proposes weight normalization, which decouples the length of neural network weight vectors from their direction to improve optimization conditioning and speed up stochastic gradient descent convergence. Inspired by batch normalization, it avoids introducing dependencies between mini-batch samples; the authors report low computational overhead, retention of much of batch normalization's speedup, and applications in supervised image recognition, generative modeling, and deep reinforcement learning.

## Practical use

Offers a reparameterization approach suited to recurrent networks and noise-sensitive training tasks, serving as a reference for comparing normalization methods and optimization efficiency.

## Evidence and limitations

The summary provides no speedup figures, specific configurations, or accuracy changes per task; applicability and advantages cannot be directly extrapolated to all networks and training conditions.

[Source](https://openai.com/index/weight-normalization)
