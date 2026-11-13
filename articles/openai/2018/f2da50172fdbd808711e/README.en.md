# Learning Montezuma's Revenge from a Single Demonstration

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-04

The article describes using a single human demonstration to build a reverse curriculum: the game starts from states near the end of the demonstration, with the start point moved earlier as capability improves, and PPO directly optimizes score. Officially reported top score is 74,500, showing that strong policies can be learned in this task once hard exploration is bypassed. However, average score dropped to 10,000 under sticky-actions testing and 8,400 under random action perturbations, revealing a clear gap between peak performance and robust generalization.

## Practical use

Offers an experimental approach for sparse-reward tasks that separates exploration from policy learning, and shows how to design curricula from demonstration states without requiring the agent to imitate demonstration actions step by step.

## Evidence and limitations

Training requires access to the full game states in the demonstration and the ability to reset the environment to those states. Results are sensitive to hyperparameters and random runs, with some runs failing to converge, and the full curriculum was not completed on other tested games.

[Source](https://openai.com/index/learning-montezumas-revenge-from-a-single-demonstration)
