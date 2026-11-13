# Retro Contest: Results

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-22

The article announces results of the first Retro Contest: 923 teams registered and 229 submitted solutions, with leading methods coming mainly from tuning or extending PPO and Rainbow. To reduce overfitting to the public leaderboard, the final evaluation used 11 separate custom levels with three random seeds per level. Champion Dharmaraja scored 4,692 out of a theoretical maximum of 10,000; the top three used pretraining followed by fine-tuning or training from scratch, highlighting the importance of transfer learning and hyperparameter choices.

## Practical use

Useful as a reference for hidden test-set design in reinforcement learning competitions and for comparing practical improvements such as exploration bonuses, action spaces, network architectures, and fine-tuning learning rates.

## Evidence and limitations

Results are limited to the Sonic benchmark and its compute budget, and the finals evaluated only the latest submissions from the top ten on the public leaderboard. Multiple changes in the winning solutions cannot individually be treated as ablation-validated independent gains.

[Source](https://openai.com/index/retro-contest-results)
