# RL²: Fast Reinforcement Learning via Slow Reinforcement Learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-09

The paper proposes RL², which uses a recurrent neural network to represent a fast RL algorithm whose weights are learned slowly via standard RL. The network receives observations, actions, rewards, and termination flags, and preserves its state across episodes of the same task. According to the official report, in experiments on random multi-armed bandits and finite MDPs, the trained model approaches hand-designed algorithms with optimality guarantees on new tasks, and it demonstrates the ability to handle high-dimensional problems in visual navigation.

## Practical use

It offers a design in which the network's state carries within-task learning while its weights carry cross-task experience, useful for studying task adaptation with few interactions.

## Evidence and limitations

Approaching algorithms with optimality guarantees does not mean RL² itself has the same guarantees; the abstract gives no specific metrics and does not show generalization to arbitrary new tasks.

[Source](https://openai.com/index/rl2)
