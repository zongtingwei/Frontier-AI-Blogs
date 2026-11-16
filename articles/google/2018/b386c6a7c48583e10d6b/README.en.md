# Open-Sourcing the TRFL Reinforcement Learning Building-Block Library

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-17

The blog introduces TRFL, an open-source TensorFlow library that packages reinforcement-learning mathematical operations used internally in agents such as DQN and DDPG behind a consistent API. It covers value learning in discrete and continuous action spaces, distributional value functions, policy methods including A2C and v-trace, and UNREAL pseudo-reward functions, with transition-batch and trajectory losses; DeepMind said at the time that it would maintain the library and welcome community contributions.

## Practical use

Developers can reuse tested losses and tensor operations to reduce implementation errors in large computational graphs and combine ideas from different papers without modifying a complete agent codebase.

## Evidence and limitations

TRFL supplies neither complete algorithms nor ready-to-run agents, and its implementations are specific to TensorFlow; the maintenance commitment describes the position at publication rather than the library's current status.

[Source](https://deepmind.google/blog/open-sourcing-trfl-a-library-of-reinforcement-learning-building-blocks)
