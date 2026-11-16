# UNREAL agent: speeding up reinforcement learning with unsupervised auxiliary tasks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-17

The blog introduces the UNREAL (UNsupervised REinforcement and Auxiliary Learning) agent, which augments A3C with two auxiliary tasks: pixel control, learning how actions affect the screen to derive useful visual features, and reward prediction, predicting onset of immediate rewards from short historical contexts with rewarding and non-rewarding histories presented equally to handle sparse rewards. Across 13 Labyrinth levels, UNREAL learns over 10x faster than the previous best A3C agent, reaching 87% of expert human performance with super-human performance on some levels; on 57 Atari games it averages 9x human performance.

## Practical use

Gives RL researchers a concrete method for improving learning speed and final performance via auxiliary tasks; the paper's pixel-control and reward-prediction designs can inform agent training. Paper link provided.

## Evidence and limitations

Results come from DeepMind's own Atari and Labyrinth evaluations, limited to games and 3D simulation; the blog reports no results in other domains.

[Source](https://deepmind.google/blog/reinforcement-learning-with-unsupervised-auxiliary-tasks)
