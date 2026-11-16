# D4RT: A Unified Model for 4D Scene Reconstruction and Tracking

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

Google DeepMind introduces D4RT (Dynamic 4D Reconstruction and Tracking), a unified encoder-decoder Transformer that processes video and uses a query mechanism answering "where is a given pixel located in 3D space at an arbitrary time, from a chosen camera view," enabling point tracking, point cloud reconstruction, and camera pose estimation within one framework. According to its technical report, it is 18x to 300x faster than prior methods, processing a one-minute video in about five seconds on a single TPU chip versus up to ten minutes for prior state-of-the-art methods.

## Practical use

Explains the query-based unified architecture for 4D reconstruction as an alternative to multiple specialized models, and its potential downstream uses in robotics, AR, and world models.

## Evidence and limitations

Efficiency and performance figures come from the official technical report (arXiv:2512.08924) self-reported evaluations; robotics and AR applications are blog outlooks without deployment validation.

[Source](https://deepmind.google/blog/d4rt-teaching-ai-to-see-the-world-in-four-dimensions)
