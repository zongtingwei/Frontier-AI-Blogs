# OpenAI Baselines: ACKTR & A2C

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-18

The article introduces the then-released ACKTR and A2C implementations: ACKTR combines actor-critic, trust-region optimization, and Kronecker-factored approximations of natural gradients to improve sample efficiency, with OpenAI reporting roughly 10% to 25% more computation per update than standard gradient updates. A2C synchronously aggregates experience from multiple actors, enabling efficient large-batch GPU computation. The article includes comparisons on Atari and other tasks and reports that its synchronous A2C outperformed its own asynchronous implementation.

## Practical use

It helps distinguish environment-interaction costs from per-update compute costs when weighing natural gradient methods against synchronous actor-critic implementations.

## Evidence and limitations

The conclusions depend on the article's implementations, hardware, and benchmarks; ACKTR hyperparameters across the 49 Atari games were tuned only on Breakout, so superiority on all tasks cannot be assumed.

[Source](https://openai.com/index/openai-baselines-acktr-a2c)
