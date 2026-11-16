# Agent57: Surpassing the Human Baseline Across Atari57

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-03-31

The blog introduces Agent57 as the first deep reinforcement learning agent to score above the human baseline on all 57 Atari 2600 games. Building on Never Give Up's long- and short-term novelty rewards and distributed off-policy learning, it adds a meta-controller that uses sliding-window UCB to select each actor's exploration preference and reward time horizon. It improves mean and median performance as well as fifth-percentile performance on the hardest games.

## Practical use

It provides a reference for adaptively balancing exploration, exploitation, and reward time horizons, and shows why evaluation should examine worst-percentile results and per-game coverage rather than averages alone.

## Evidence and limitations

The findings are limited to Atari57. The official report notes substantial computation and training time, room for better data efficiency and average performance, and results far from optimal in some games; they do not establish general intelligence.

[Source](https://deepmind.google/blog/agent57-outperforming-the-human-atari-benchmark)
