# PopArt: Preserving Outputs Precisely while Adaptively Rescaling Targets

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-09-13

This DeepMind blog introduces PopArt, a technique addressing how differing reward scales in multi-task reinforcement learning cause agents to favor tasks with arbitrarily larger rewards. PopArt estimates the mean and spread of targets (such as game scores) and normalizes them to stabilize learning, while compensating network updates so previously learned outputs are preserved. Applied to IMPALA, a single agent trained with PopArt achieved above-human median performance across 57 diverse Atari games.

## Practical use

Explains the concrete mechanism of adaptive reward normalization in multi-task RL and why it outperforms reward clipping, illustrated by the Ms. Pac-Man example where clipping causes agents to only eat pellets.

## Evidence and limitations

Results come from DeepMind's experiments at the time and the arXiv paper (1809.04474), limited to 57 Atari games and the IMPALA architecture; the blog reports no validation on real-world multi-modal domains.

[Source](https://deepmind.google/blog/preserving-outputs-precisely-while-adaptively-rescaling-targets)
