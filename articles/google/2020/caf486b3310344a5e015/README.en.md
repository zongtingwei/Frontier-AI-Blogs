# Acme: DeepMind's open-source distributed reinforcement learning framework

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-01

The blog introduces Acme, DeepMind's open-source RL framework aiming at reproducibility of methods and results, simpler algorithm design, and more readable agent code. Its design splits agents into 'acting' and 'learning from data' components, enabling seamless transitions between small- and large-scale experiments; it ships with Reverb, a purpose-built data storage system for experience replay (also supporting FIFO and priority queues), plus single-process implementations of agents like D4PG, MPO, DQN, and R2D2, benchmarked on the control suite, Atari, and bsuite.

## Practical use

Lets researchers and students experiment small-scale and scale to distributed training with the same acting/learning code; even modest parallelisation (4 actors) cuts the time to learn an optimal policy to under half on small control domains.

## Evidence and limitations

The first release focused on single-process agents; the parallelisation speedups reported apply to specific environments and tasks (e.g., D4PG on continuous control and Atari) and may not generalise equally.

[Source](https://deepmind.google/blog/acme-a-new-framework-for-distributed-reinforcement-learning)
