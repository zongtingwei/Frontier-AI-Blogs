# Equivalence between policy gradients and soft Q-learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-21

The summary reports that under entropy-regularized reinforcement learning, soft Q-learning is exactly equivalent to a policy gradient method, and the authors point out a connection between Q-learning methods and natural policy gradient methods. They report that the entropy-regularized version performs comparably or slightly better on Atari than the standard version, and they construct a Q-learning method that needs no target network or ε-greedy exploration schedule and whose learning dynamics resemble A3C.

## Practical use

Provides a theoretical lens for unifying value-based learning and policy optimization, useful as a reference for comparing algorithm update mechanisms and exploration regularization.

## Evidence and limitations

The equivalence holds under conditions such as entropy regularization and cannot be generalized to claim all Q-learning and policy gradient implementations are identical. The page offers no proofs, concrete scores, or experimental details.

[Source](https://openai.com/index/equivalence-between-policy-gradients-and-soft-q-learning)
