# Proximal Policy Optimization

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-20

The article introduces PPO, which balances ease of implementation, sample efficiency, and tuning cost by controlling how much the policy changes between updates. Compared with an earlier version using an adaptive KL penalty, the new objective supports stochastic gradient descent and removes the penalty's adaptive tuning. OpenAI reported it leading on continuous control benchmarks and approaching the more complex ACER on Atari, released parallel implementations of PPO and TRPO, and later stated the GPU-based PPO2 was roughly three times faster on Atari.

## Practical use

Useful for understanding why the size of policy updates affects training stability and for weighing complexity, sample efficiency, and speed when choosing reinforcement learning baselines.

## Evidence and limitations

The performance and speed comparisons reflect tests and implementations at the time of publication. The provided text omits the objective function itself, so the algorithm cannot be reconstructed from it alone, and the historically default algorithm should not be assumed to be the current state of the art.

[Source](https://openai.com/index/openai-baselines-ppo)
