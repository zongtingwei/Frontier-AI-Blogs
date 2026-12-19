# Procgen Benchmark

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-03

OpenAI released the Procgen Benchmark, 16 procedurally generated environments that directly measure how quickly reinforcement learning agents learn generalizable skills, with each environment able to generate separate training and test sets. In official experiments, PPO was trained for 200 million steps on training sets ranging from 100 to 100,000 levels; agents clearly overfit on small training sets in nearly all environments, and some environments required up to 10,000 levels to close the generalization gap, with the team reporting that 500–1,000 distinct levels are typically needed to generalize to new levels. The environments support easy and hard difficulty modes, with easy requiring roughly one-eighth of the training resources.

## Practical use

Useful for comparing the generalization ability and sample efficiency of different RL algorithms, and its findings on training set size versus generalization gap serve as a reference for designing RL benchmarks that require diverse environment distributions.

## Evidence and limitations

Results come from OpenAI's own PPO experiments in these environments, which are 2D game-like settings emphasizing visual recognition and low-level motor control; the reported level-count thresholds and performance trends are team-reported, and applicability to complex environments (such as Dota- or StarCraft-like settings) was not verified.

[Source](https://openai.com/index/procgen-benchmark)
