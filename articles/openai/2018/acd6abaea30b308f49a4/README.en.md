# Retro Contest

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-04-05

The article introduces the Retro Contest, launched at the time to evaluate reinforcement learning's ability to learn quickly from prior experience, using Sonic training levels and unseen custom test levels. Each test level allowed roughly one million timesteps, or eighteen hours of game interaction; the team reported that pretraining plus fine-tuning nearly doubled PPO's score, though it still fell well short of humans. Accompanying releases included the initial Gym Retro, algorithm baselines, and human playthrough records.

## Practical use

Offers an evaluation approach distinguishing memorization of training environments from adaptation to new tasks, plus experimental resources for research on transfer learning, demonstration learning, and exploration.

## Evidence and limitations

It mainly tests level transfer within the same game series and cannot directly represent cross-game or real-world generalization. Exploits like score farming and wall-clipping also show that reward scores do not necessarily correspond to normal game completion.

[Source](https://openai.com/index/retro-contest)
