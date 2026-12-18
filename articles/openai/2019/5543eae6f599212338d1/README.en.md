# Neural MMO: A massively multiagent game environment for reinforcement learning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-04

OpenAI released Neural MMO, a persistent, open-ended multiagent game environment for RL agents that supports large, variable numbers of agents, with experiments using 128 agents in each of 100 concurrent servers. The environment includes procedurally generated maps, food and water foraging systems, and three combat modes. According to the authors, increasing concurrent players expanded exploration, and increasing population size promoted niche differentiation.

## Practical use

Useful for learning the design standards for multiagent RL benchmark environments (persistence, scale, efficiency, scalability) and the PyTorch- and Ray-based distributed training implementation in the released source code.

## Evidence and limitations

The evaluation results are the authors' initial experiments and tournament-style comparisons in their own environment, not third-party verified. The environment was planned for open-source extension at the time, and the original post does not describe subsequent maintenance.

[Source](https://openai.com/index/neural-mmo)
