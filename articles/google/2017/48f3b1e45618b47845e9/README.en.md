# Distributional Reinforcement Learning Beyond Average Rewards

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-24

The blog introduces reinforcement learning that models the full value distribution rather than only average reward, using a distributional form of Bellman's equation to retain distinct outcomes. The researchers replaced DQN's single output with 51 possible values and changed the learning rule, reporting 75% of a trained DQN's performance in 25% of the time and substantially outperforming comparable approaches. Atari experiments also show how distributions can represent uncertainty from partial observability and the agent's own behavior.

## Practical use

Offers a concrete method and experimental reference for distinguishing safe and risky choices, disentangling sources of randomness, and designing auxiliary predictions and distributional value learning.

## Evidence and limitations

The evidence comes from the paper's experiments, including Atari 2600, and the authors describe the approach as early-stage. Equivalent gains cannot be assumed for every environment or real-world task.

[Source](https://deepmind.google/blog/going-beyond-average-for-reinforcement-learning)
