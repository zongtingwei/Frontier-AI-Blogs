# AlphaGenome Atlas: A predictive map of every possible DNA letter change in the human genome

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-08

AlphaGenome Atlas precomputes the molecular effects of 9 billion single-base variants across the human genome, combining AlphaGenome and AlphaMissense predictions into an AVI score to prioritize and interpret both coding and non-coding variants. According to the blog, a collaborator found that a DNM1 variant creates an aberrant splice site leading to protein elongation, with the prediction validated by experimental screening. In data from over 54,000 UK Biobank participants, grouping rare variants by predicted molecular effect uncovered 22% more non-coding genetic associations.

## Practical use

Useful for filtering candidate rare-disease variants, generating splice or gene-expression mechanism hypotheses via AVI feature attribution, and designing follow-up validation experiments with sequence motif resources; also serves as a reference for burden-style grouping analyses of non-coding rare variants.

## Evidence and limitations

The atlas is largely model predictions; validation of some variants does not validate the whole map, and population genetic associations are not causal or clinical proof. The blog gives no detailed numbers for its claimed benchmark-leading performance, and the model is explicitly not validated or approved for clinical use, not a substitute for medical advice, diagnosis, or treatment.

[Source](https://deepmind.google/blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome)
