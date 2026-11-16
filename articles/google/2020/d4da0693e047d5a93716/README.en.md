# AlphaFold: Using AI to Predict Three-Dimensional Protein Structures

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-01-15

The blog describes the CASP13 version of AlphaFold, which predicts distributions of distances between amino-acid residue pairs and angles between connecting chemical bonds from a genetic sequence, then combines the probabilities into structure scores. It searches for complete structures in two ways: repeatedly replacing structural pieces with fragments proposed by a generative network, or optimising scores by gradient descent over entire protein chains. The official report places the system first among CASP13 entrants and quotes the CASP organisers as calling the advance in computational prediction unprecedented; the corresponding code was released.

## Practical use

It clarifies the technical path from sequence to distances, angles, and three-dimensional structures, and points to the code released at the time for studying or replicating the CASP13 results.

## Evidence and limitations

These are computational predictions and officially reported CASP13 results, not wet-lab or clinical validation. Disease research, drug discovery, protein design, and pollutant degradation are presented as potential uses, and the blog states that quantifiable impact requires further work.

[Source](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery-2020)
