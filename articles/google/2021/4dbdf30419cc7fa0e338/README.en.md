# AlphaFold for Accurate Protein Structure Prediction and Proteome-Scale Databases

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-22

The blog describes AlphaFold's two-stage network: it learns pairwise residue representations from a sequence and MSA, then predicts residue rotations and translations to produce atomic coordinates. In CASP14 blind assessment, most targets were predicted with high accuracy, with average RMSD-Cα below 1Å over the best-predicted 95% of residues; pLDDT and PAE estimate local confidence and relative domain positions. At the time, DeepMind released a JAX implementation and shared full-chain predictions with EMBL-EBI through AlphaFold DB.

## Practical use

Users can filter and interpret predictions using pLDDT and PAE, particularly for domain packing. Open-source inference and species-level bulk downloads then supported structural studies across large sequence databases.

## Evidence and limitations

Coordinates remain predictions rather than experimental structures. pLDDT below 50 should only indicate possible disorder; inter-domain accuracy was evaluated less extensively than intra-domain accuracy. Complexes, non-protein components, dynamics, and point-mutation responses remained open problems, and the V100 timing excludes MSA assembly.

[Source](https://deepmind.google/blog/enabling-high-accuracy-protein-structure-prediction-at-the-proteome-scale)
