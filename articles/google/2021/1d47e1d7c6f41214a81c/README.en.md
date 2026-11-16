# EigenGame: Reformulating PCA as a Multi-agent Game

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-05-06

This blog introduces EigenGame, DeepMind's Outstanding Paper Award winner at ICLR 2021, which recasts principal component analysis (PCA) from a single-agent optimization problem into a multi-agent game: each player controls an eigenvector, with utilities combining variance maximization and alignment penalties, and the game's Nash equilibrium is the PCA solution. Players update independently and in parallel, so the algorithm distributes across dozens of Google Cloud TPUs and finds principal components within hours on hundred-terabyte datasets with millions of features, with update rules connected to Hebbian learning.

## Practical use

Provides a parallelizable new approach to large-scale PCA/SVD computation and a concrete mechanism-design case for building multi-agent utilities and updates.

## Evidence and limitations

Scalability claims are based on experiments on specific hardware (TPUs) at the time; the blog gives no full comparison against traditional PCA algorithms, and details require the original paper and follow-up EigenGame Unloaded.

[Source](https://deepmind.google/blog/game-theory-as-an-engine-for-large-scale-data-analysis)
