# Elastic Weight Consolidation: mitigating catastrophic forgetting in neural networks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-13

The blog introduces Elastic Weight Consolidation (EWC), an algorithm addressing 'catastrophic forgetting', where neural networks overwrite previous knowledge when learning a new task. Inspired by synaptic consolidation in neuroscience, it computes each connection's importance after learning a task and protects connections from modification in proportion to that importance. In sequential Atari game experiments, an agent without EWC barely learns a single game, while with EWC it can learn several games one after another.

## Practical use

It offers a low-overhead continual learning method published in PNAS, directly useful for readers studying multi-task learning, incremental agent learning, and tests of synaptic consolidation theory.

## Evidence and limitations

Experiments were limited to sequential Atari game learning and similar settings; the blog gives no broader task results. Effectiveness depends on the importance estimates, making it a methodological reference rather than a universal solution.

[Source](https://deepmind.google/blog/enabling-continual-learning-in-neural-networks)
