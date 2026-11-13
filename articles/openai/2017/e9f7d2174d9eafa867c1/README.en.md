# OpenAI Baselines: DQN

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-24

The article introduces the then-newly released OpenAI Baselines, whose first batch included DQN plus the Double Q Learning, Prioritized Replay, and Dueling DQN variants, aiming to provide reliable implementations matching published results. Drawing on Atari debugging cases, the authors stress comparing random policies, checking preprocessed observations, fixing bugs before tuning hyperparameters, and verifying that a paper's stated gradients match the actual ones. The goal is to avoid mistaking a flawed baseline for genuine algorithmic improvement.

## Practical use

Useful for designing reinforcement learning reproduction and code-review workflows, especially for catching silent issues in preprocessing, gradients, and exploration-rate settings that affect results without raising errors.

## Evidence and limitations

This is a historical release and experience writeup; the authors' spot-check of ten implementations does not generalize to all projects. The provided text omits complete run commands and numerical evaluation tables.

[Source](https://openai.com/index/openai-baselines-dqn)
