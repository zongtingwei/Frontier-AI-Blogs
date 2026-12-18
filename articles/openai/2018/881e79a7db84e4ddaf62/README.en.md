# OpenAI Five: Five Neural Networks Beat Amateur Human Teams in Dota 2

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-25

The blog reports that OpenAI Five, a team of five neural networks, has begun defeating amateur Dota 2 human teams under constrained conditions, with a goal of challenging top professional players in August that year using a restricted hero pool. The system self-plays the equivalent of 180 years of games per day, trained with scaled-up Proximal Policy Optimization on 256 GPUs and 128,000 CPU cores, using a separate LSTM per hero, with no human data or search. The blog claims this shows reinforcement learning can achieve long-horizon planning at large compute scale without fundamentally new algorithms, while noting limitations: no invisibility heroes, only five invulnerable couriers, and last-hitting skill around the median Dota player level.

## Practical use

Readers can learn the four difficulties of Dota 2 as an AI benchmark (long horizon, partial observability, high-dimensional action and observation spaces) and the corresponding technical solutions, including gamma decay with a five-minute half-life, randomized training, playing 20% of games against past versions to prevent strategy collapse, the team spirit hyperparameter coordinating the five networks, and the Rapid general RL training system's rollout/optimizer architecture—useful reference for large-scale self-play training.

## Evidence and limitations

The win record only covers amateur, semi-pro, and internal company teams under restricted rules; top professional players were not beaten. The AI reads structured game state directly rather than pixels, and its operation speed and reaction time (~80ms) exceed human capabilities, so conditions are not fully equivalent to humans. The goals and roadmap (e.g., preparing for The International) were only plans at the time; the blog does not report final results.

[Source](https://openai.com/index/openai-five)
