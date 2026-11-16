# AlphaGo Zero: starting from scratch without human knowledge

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-18

The blog describes AlphaGo Zero, published in Nature: unlike previous versions, it does not learn from human games but trains purely by self-play from completely random play, using a single neural network combined with a search algorithm and iteratively retraining itself. According to the official report, after three days of self-play it defeated the previously published version that beat Lee Sedol by 100 games to 0, and after 40 days surpassed 'Master', the version that beat Ke Jie, reaching an Elo above 5000; during training it also discovered unconventional strategies and new moves. The blog suggests similar techniques could, if applied to structured problems such as protein folding, energy reduction or new materials, benefit society.

## Practical use

Explains the key design of tabula-rasa self-play reinforcement learning (single network, no hand-engineered features, no rollouts) and its experimental results; a classic case study for learning without human priors.

## Evidence and limitations

Match results and Elo figures are from the official report and are limited to Go, a fully information-symmetric perfect-information game; extensions to protein folding and other domains are the authors' outlook and were not experimentally validated in this work.

[Source](https://deepmind.google/blog/alphago-zero-starting-from-scratch)
