# Evolved Policy Gradients

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-04-18

The article introduces Evolved Policy Gradients (EPG), an experimental meta-learning method that encodes task experience into a learnable loss function rather than directly into a policy or policy initialization. The inner loop trains a policy from scratch, while the outer loop optimizes the loss network via evolution strategies based on the resulting returns. In official experiments, a loss learned on right-side goals helped the agent learn to reach new left-side goals and adapt faster than PPO in tests.

## Practical use

Serves as a reference for optimizing the learning algorithm itself, exploration priors, and out-of-distribution task adaptation, especially for comparing loss-learning versus policy-learning meta-learning approaches.

## Evidence and limitations

Generalization evidence comes from a small set of related tasks, and the learned loss is unlikely to apply directly to very different tasks. The authors explicitly state EPG trades generality for performance, so it cannot be claimed to universally outperform standard RL.

[Source](https://openai.com/index/evolved-policy-gradients)
