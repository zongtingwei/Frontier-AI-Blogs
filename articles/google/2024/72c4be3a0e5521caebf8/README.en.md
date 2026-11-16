# AlphaChip Accelerates Chip Layout with Reinforcement Learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-26

AlphaChip treats chip floorplanning as a game, placing components one at a time and receiving a reward based on final layout quality. An edge-based graph neural network learns relationships among components and generalizes across chips; Google reports layouts that are superhuman or comparable in hours rather than weeks or months of human effort. The method was used in three generations of Google TPUs since 2020 and for Axion processors, while MediaTek extended it to improve power, performance, and area in advanced chips; the blog also announces a Nature addendum, a pretrained checkpoint, and the AlphaChip name.

## Practical use

It explains how pretraining, graph representations, and search combine in floorplanning and traces the path from an open method to TPU and external chip-design applications.

## Evidence and limitations

Performance and impact claims mainly come from Google and its partners, without a common third-party comparison in the blog; partner quotations are endorsements. Extension to logic synthesis, manufacturing, and other stages remained a future ambition.

[Source](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design)
