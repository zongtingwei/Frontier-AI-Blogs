# AlphaGenome: a DNA sequence model for interpreting regulatory variants

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-25

The blog introduces AlphaGenome, a DNA sequence model that takes inputs up to 1 million base-pairs and predicts thousands of molecular properties characterizing regulatory activity, with efficient variant scoring. Its architecture combines convolutional and transformer layers, trained on data from public consortia including ENCODE, GTEx, 4D Nucleome, and FANTOM5. According to the blog, it outperformed the best external models on 22 of 24 single-sequence evaluations and matched or exceeded them on 24 of 26 variant-effect evaluations; a January 2026 update notes the research was published in Nature with code released.

## Practical use

Non-commercial researchers can use the AlphaGenome API to assess a variant's effects on splicing, expression, and other regulatory modalities in a single call, speeding up disease-mechanism hypothesis generation; the blog's T-ALL case study predicted TAL1 activation, replicating a known disease mechanism.

## Evidence and limitations

The model has not been designed or validated for personal genome prediction or clinical use; predictions are research-only. Capturing very distant regulatory elements over 100,000 letters away remains a challenge, and molecular predictions do not give the full picture of how variants lead to complex traits or diseases.

[Source](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome)
