# Agents that imagine and plan: imagination-based planning architectures

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-20

The blog introduces approaches from two DeepMind papers on imagination-based planning. Agents equipped with an 'imagination encoder' neural network learn to extract information from internal simulations useful for future decisions while ignoring irrelevant content, tolerating imperfect environment models, adapting the number of imagined trajectories, and learning different planning strategies. On Sokoban and a spaceship navigation task, imagination-augmented agents considerably outperform imagination-less baselines, solving tasks with fewer imagination steps.

## Practical use

Shows how to plan with learned internal simulations under imperfect models; the architectural designs (encoder, manager component, trade-offs among multiple models) serve as a reference for model-based RL research.

## Evidence and limitations

Experiments were only on simulated tasks such as Sokoban and spaceship navigation, with each level attempted once as part of the design; the blog acknowledges scalable rich model-based agents still require further research.

[Source](https://deepmind.google/blog/agents-that-imagine-and-plan)
