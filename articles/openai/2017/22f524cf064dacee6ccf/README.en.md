# Learning to model other minds

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-14

The article introduces Learning with Opponent-Learning Awareness (LOLA), where an agent predicting the opponent's next learning step when updating its own policy and deliberately shaping that update to increase its future returns. In iterated prisoner's dilemma and coin games, the paper reports the emergence of reciprocal cooperation; the method can either use the opponent's policy or build opponent models from behavior trajectories. The article also notes that its strong performance depends on large batches and full trajectories, with high compute and memory costs, and that the opponent-modeling variant can be unstable.

## Practical use

It helps readers understand how to explicitly account for opponents' learning updates in multi-agent training and serves as an algorithmic reference for research on selfish cooperation and opponent modeling.

## Evidence and limitations

The cooperation results are limited to the games described and do not amount to human-like theory of mind; opponent-modeling errors, training instability, and resource costs restrict applicability.

[Source](https://openai.com/index/learning-to-model-other-minds)
