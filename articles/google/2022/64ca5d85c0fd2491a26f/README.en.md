# BYOL-Explore: Exploration with Bootstrapped Prediction

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-20

The blog introduces BYOL-Explore, a curiosity-driven exploration agent inspired by BYOL. It learns a world representation by predicting its own future representation and uses representation-level prediction error as intrinsic reward to train an exploration policy, learning world representation, dynamics, and exploration policy together. On DM-HARD-8, a suite of visually complex, hard-exploration 3D tasks, it outperformed RND and ICM in mean capped human-normalised score (CHNS); it achieved super-human performance on the ten hardest exploration Atari games with a simpler design than Agent57 and Go-Explore.

## Practical use

Useful as a reference for a simple scheme using representation prediction error as intrinsic reward; the blog reports that a single network trained across all DM-HARD-8 tasks made progress without human expert demonstrations, relevant to hard-exploration research.

## Evidence and limitations

Results are the blog's self-reported evaluations at the time, limited to DM-HARD-8 and a subset of Atari games; the blog acknowledges the method does not yet apply to highly stochastic environments and would need a probabilistic world model.

[Source](https://deepmind.google/blog/byol-explore-exploration-with-bootstrapped-prediction)
