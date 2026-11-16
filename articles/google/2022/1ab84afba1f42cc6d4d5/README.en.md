# AlphaFold: Computational Prediction of Three-Dimensional Protein Structures

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-15

The blog introduces the early AlphaFold system for predicting three-dimensional protein structure from genetic sequence alone, ranking first among CASP13 entrants and focusing on de novo modeling without previously solved protein templates. Both methods used neural networks to predict distances between amino-acid residues and angles between connecting chemical bonds, converting these predictions into structure scores: one generated and repeatedly substituted new fragments, while the other applied gradient descent directly to entire protein chains. The article connects structure prediction to disease research, drug discovery, and protein design, but presents these applications as future potential.

## Practical use

It explains the technical path from sequence to distance and angle distributions, structure scoring, and conformational search, contrasting fragment generation with whole-chain gradient-descent optimization; the CASP ranking supplies a computational-prediction competition reference from that period.

## Evidence and limitations

This was an official report of early CASP13 results, with the paper unpublished at the time. Although the page adds a note about structure predictions released in July 2022, the article's evidence remains computational competition performance, not wet-lab validation, drug efficacy, or clinical outcomes. Disease treatment, environmental applications, and reduced experimental costs were not quantitatively demonstrated.

[Source](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery)
