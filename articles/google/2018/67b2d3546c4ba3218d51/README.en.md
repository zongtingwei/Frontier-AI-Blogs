# ∂ILP: Learning Interpretable Rules from Noisy Data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-29

The blog introduces ∂ILP, which combines deep-learning perception with symbolic program synthesis. It searches program space using gradient descent and revises rules when program outputs conflict with reference data. In a task comparing numbers represented by images, a standard neural network generalized to new images but not unseen digit pairs; ∂ILP learned transitivity of the less-than relation and retained low test error after seeing only 40% of digit pairs.

## Practical use

It explains an approach to combining visual and symbolic generalization with data efficiency and readable, verifiable rules, and offers research direction for integration with reinforcement-learning agents or larger deep-learning modules.

## Evidence and limitations

The evidence concerns the specific induction experiments and the JAIR paper described at the time. The 40% result does not establish a general advantage across tasks, and reinforcement-learning integration remained future work.

[Source](https://deepmind.google/blog/learning-explanatory-rules-from-noisy-data)
