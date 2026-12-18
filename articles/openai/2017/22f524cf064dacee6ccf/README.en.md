# Learning to Model Other Minds

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-14

OpenAI and the University of Oxford introduce LOLA (Learning with Opponent-Learning Awareness), a reinforcement learning algorithm in which an agent accounts for other agents' learning when updating its own policy. By differentiating through the opponent's expected learning step, a LOLA agent shapes the opponent's learning direction to benefit its own returns. In iterated prisoner's dilemma and the coin game, LOLA agents discovered selfish yet cooperative strategies (like tit-for-tat or mostly picking up their own colored coins) that methods like Independent PPO failed to learn; the algorithm has two variants, LOLA with direct access to the opponent's policy and LOLA-OM which estimates opponent parameters from trajectories.

## Practical use

Useful for understanding how opponent modeling is implemented in multi-agent RL: differentiating through expected opponent policy-gradient updates to shape others' learning, and estimating second-order terms via the policy gradient theorem with samples to fit deep RL settings. Directly relevant for studying cooperative strategies in multi-agent games such as iterated prisoner's dilemma and the coin game.

## Evidence and limitations

LOLA relies on large batch sizes and full roll-outs for variance reduction, imposing high memory and compute costs, and can be unstable under LOLA-OM opponent modeling, which the blog says it hopes to improve. Results come only from game environment experiments with no real-world scenarios; direct LOLA requires access to other agents' policies, while LOLA-OM can only estimate opponent parameters from observed trajectories.

[Source](https://openai.com/index/learning-to-model-other-minds)
