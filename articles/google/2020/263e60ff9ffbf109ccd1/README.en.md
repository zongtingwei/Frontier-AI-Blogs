# RL Unplugged Provides Standardized Benchmarks for Offline Reinforcement Learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-24

The blog motivates offline reinforcement learning by the cost and potential danger of online exploration in real systems such as power plants, robots, healthcare, and self-driving cars. RL Unplugged provides logged datasets, a unified data API, varied environments, clear evaluation protocols, and reference baselines. Its domains include DM Control Suite, Atari 2600, RWRL, and DM Locomotion, with properties underrepresented in prior offline-RL literature, including partial observability, high-dimensional images, diverse action spaces, exploration challenges, non-stationarity, and stochasticity.

## Practical use

Researchers can compare offline algorithms under common data and protocols, use reference baselines, and improve reproducibility without actors interacting with the environment.

## Evidence and limitations

The introduction reports no algorithmic performance or safety findings. Standardized benchmarks improve comparability but do not establish the effectiveness or deployment safety of learned policies in real power plants, healthcare systems, or vehicles.

[Source](https://deepmind.google/blog/rl-unplugged-benchmarks-for-offline-reinforcement-learning)
