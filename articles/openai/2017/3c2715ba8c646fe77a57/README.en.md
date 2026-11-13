# Learning a hierarchy

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-26

The article introduces the hierarchical reinforcement learning algorithm meta-learning shared hierarchies (MLSH), where a master policy selects sub-policies at fixed time intervals, converting long-horizon tasks into shorter sequences of high-level actions. During training, sub-policies are shared across tasks while a new master policy is learned for each sampled task, seeking reusable behavioral components that aid fast adaptation to new tasks. In a MuJoCo Ant navigation environment of nine mazes, the algorithm discovers directional walking or crawling skills and reuses them in larger tasks.

## Practical use

It provides a concrete structure for long-horizon control and cross-task skill reuse, with a meta-learning design of shared sub-policies and re-trained master policies to reference.

## Evidence and limitations

The results come mainly from a simulated navigation environment, and the paper gives no systematic quantitative comparisons, so transfer benefits on other tasks or physical robots cannot be inferred.

[Source](https://openai.com/index/learning-a-hierarchy)
