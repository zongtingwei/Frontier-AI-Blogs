# OpenAI Retro Contest: Testing RL Generalization with Sonic the Hedgehog

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-04-05

OpenAI announced a transfer learning competition (April 5 to June 5, 2018) where participants trained on levels from Sonic the Hedgehog games and were evaluated on never-before-seen custom levels, with only about 18 hours (1 million timesteps) of budget per test level. Official baselines showed that even with transfer learning, RL algorithms remained far below human performance; pretraining plus fine-tuning roughly doubled PPO's scores on test levels. OpenAI also released the Gym Retro platform (30 SEGA Genesis and 62 Atari 2600 games), a technical report, retro-baselines code, and a dataset of human playthrough recordings.

## Practical use

Useful for understanding how RL generalization benchmarks were designed at the time, the PPO transfer learning baseline results, how to integrate with Gym Retro, and approaches like sampling random start states from human recordings or imitation learning.

## Evidence and limitations

The content reflects the state of the 2018 contest, and Gym Retro was in beta. Baseline results cover only Rainbow DQN, PPO, JERK, and human comparisons, with algorithms far below human performance; the transfer learning conclusion is limited to PPO on this benchmark and does not generalize to other tasks.

[Source](https://openai.com/index/retro-contest)
