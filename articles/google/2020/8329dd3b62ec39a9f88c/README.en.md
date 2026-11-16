# AlphaFold2: A Solution to the 50-year-old Protein Folding Problem at CASP14

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-11-30

The blog announces that the latest AlphaFold system was recognized by CASP14 organizers as a solution to the 50-year-old protein folding grand challenge. In the CASP14 blind assessment, AlphaFold achieved a median 92.4 GDT across all targets, with average error around 1.6 Angstroms, and a median 87.0 GDT in the hardest free-modelling category. The system uses an attention-based neural network that iteratively reasons over a spatial graph of residues using multiple sequence alignments and residue-pair representations, trained on ~170,000 PDB structures with roughly 16 TPUv3s over a few weeks.

## Practical use

Explains AlphaFold2's method framework, CASP14 results and confidence measures, helping readers understand how computational structure prediction complements experimental determination, especially for hard-to-crystallize proteins like membrane proteins.

## Evidence and limitations

Accuracy is based on the CASP14 blind assessment and not every predicted structure is perfect; no peer-reviewed paper was published at the time, and problems like protein complexes and interactions with DNA/RNA remained unsolved; the SARS-CoV-2 predictions (ORF3a, ORF8) had only just been experimentally confirmed.

[Source](https://deepmind.google/blog/alphafold-a-solution-to-a-50-year-old-grand-challenge-in-biology)
