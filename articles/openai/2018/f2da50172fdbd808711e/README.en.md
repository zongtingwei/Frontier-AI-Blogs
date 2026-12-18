# Learning Montezuma's Revenge from a single demonstration: a demonstration state-reset curriculum method

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-04

OpenAI's blog describes training an agent on the Atari game Montezuma's Revenge from a single human demonstration, achieving a score of 74,500, above previously published results. Each RL episode starts from a state reset to a point in the demonstration: PPO first learns near the demonstration's end, and once the agent matches or exceeds the demonstrator's remaining score in at least 20% of rollouts, the start point is progressively moved back toward the game's beginning until the agent completes the game from the initial state without the demonstration. This decomposes exploration into a curriculum of short action-sequence subtasks, reducing learning time from exp(N) to linear in N.

## Practical use

Useful for understanding how demonstration-based state resets can build a curriculum that separates and simplifies exploration and learning in RL. The method directly optimizes game score rather than imitating the demonstration, avoiding overfitting to suboptimal play; the blog also compares against DeepMind's imitation learning approach and shares hyperparameter tuning experience, such as PPO entropy coefficients.

## Evidence and limitations

Results are limited to Montezuma's Revenge and similar specific Atari games; the method requires resetting the environment to arbitrary states and access to the demonstration's full game state, which imitation learning methods do not need. The method failed to find effective curriculum training hyperparameters on games like Gravitar and Pitfall, runs show large random variance with some not converging, and generalization remains weaker than humans under perturbation tests: an average of 10,000 points under sticky-action testing and 8,400 under a 1% random-action test.

[Source](https://openai.com/index/learning-montezumas-revenge-from-a-single-demonstration)
