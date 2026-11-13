# Procgen Benchmark

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-03

Procgen Benchmark comprises 16 procedurally generated environments that measure both sample efficiency and generalization in reinforcement learning by generating separate training and test levels. Training with PPO across different level counts, the authors found agents strongly overfit to small training sets in almost all environments, with some requiring up to 10,000 levels to close the generalization gap. Fixed level orderings can create an illusion of training progress, while randomized testing reveals agents have not mastered the overall level distribution.

## Practical use

A concrete reference for RL evaluation design: separating training from unseen levels, varying training-set diversity, and avoiding judging mastery by training reward alone.

## Evidence and limitations

Results come from the paper's game environments and specified training setups; the opening 500–1000-level generalization observation does not mean the gap is fully eliminated, and extension to more complex tasks remains an expectation.

[Source](https://openai.com/index/procgen-benchmark)
