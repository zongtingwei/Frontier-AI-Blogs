# DeepNash Masters Stratego with Game Theory and Deep Reinforcement Learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-01

Published in Science, DeepNash learned the imperfect-information board game Stratego from scratch through self-play. Rather than explicitly modelling an opponent's private state or using Monte Carlo tree search, it employs Regularised Nash Dynamics (R-NaD) to move towards a Nash equilibrium. The official report states that it won more than 97% of games against leading Stratego bots and 84% against top human experts on Gravon, earning an all-time top-three ranking while developing randomised deployments, information-gathering, and bluffing.

## Practical use

It provides a reproducible case study for imperfect-information, long-horizon, two-player zero-sum games, with open-source R-NaD code supporting research into equilibrium learning and strategic randomisation.

## Evidence and limitations

The win rates are limited to the listed bots, Gravon matches, and platform ranking at that time; Stratego performance does not establish effective real-world decision-making. R-NaD can be directly applied to other two-player zero-sum games, but multi-participant uses such as traffic management remain proposals without reported results.

[Source](https://deepmind.google/blog/mastering-stratego-the-classic-game-of-imperfect-information)
