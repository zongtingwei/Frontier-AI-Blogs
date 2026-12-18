# OpenAI Baselines: ACKTR & A2C

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-18

OpenAI Baselines added two reinforcement learning algorithm implementations: ACKTR (Actor-Critic using Kronecker-factored Trust Region) and A2C, a synchronous, deterministic variant of A3C. ACKTR updates along natural gradient directions, making it more sample-efficient than first-order methods like A2C, and its KFAC update costs only about 10-25% more computation per update than a standard gradient update. OpenAI reported that synchronous A2C outperforms its asynchronous counterpart and is more cost-effective than A3C on a single-GPU machine.

## Practical use

The post explains the principles behind and trade-offs between the two algorithms, and includes benchmarks across 49 Atari games comparing ACKTR against A2C, PPO, and ACER, which can inform algorithm selection.

## Evidence and limitations

Performance comparisons rest on Atari benchmarks at the time of publication and official reports; ACKTR hyperparameters were tuned only on Breakout, and results reflect the blog's release date rather than current versions.

[Source](https://openai.com/index/openai-baselines-acktr-a2c)
