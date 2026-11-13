# Upper Confidence Bound Exploration with Q-Function Ensembles

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/10774e5ee4ed78eb105a4d8a688feb7038a8f824c7cbc51f13e23310ad18e927.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes a deep reinforcement learning exploration method that approximates a posterior over the optimal Q-function using independently initialized network heads with shared convolutional layers, trained with experience replay and Double DQN target networks; beyond an ensemble majority-vote baseline, it constructs an upper confidence bound (UCB) from each action's mean Q-value plus a weighted standard deviation to favor valuable or uncertain actions. Experiments used 10 heads and an exploration weight of 0.1, training for 40 million frames per game with two runs on each of 49 Atari games; using the maximum mean reward over 100 consecutive episodes, the report states that UCB achieved the highest score among four methods on 30 games, while ensemble voting also beat Double DQN and Bootstrapped DQN on most games. UCB outperformed published A3C+ results on 28 games despite A3C+ having trained for 200 million frames, although training conditions differed; an additional InfoGain reward encouraged exploration through disagreement among the networks' action distributions, but its benefits depended on the game and temperature parameter and were not consistent.

## Practical use

The study provides a reference for discrete-action reinforcement learning exploration, comparing majority voting with a mean-plus-uncertainty bonus to distinguish the contributions of ensembling and the exploration rule. Appendix hyperparameters and per-game results can inform replication experiments.

## Evidence and limitations

Evidence is limited to Atari, with only two runs per game and main-table scores based on the best rolling window during training. Both the Q-function posterior and UCB are approximate, with no demonstrated theoretical coverage guarantee for deep-network confidence bounds, and differing training budgets prevent conclusions about universal superiority or real-world performance.

[Source](https://arxiv.org/pdf/1706.01502)
