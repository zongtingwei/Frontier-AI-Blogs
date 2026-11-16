# AlphaProteo: Generating Novel Proteins That Bind Target Molecules

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-05

The blog introduces AlphaProteo, Google DeepMind's first AI system for designing protein binders. Trained on Protein Data Bank data and over 100 million AlphaFold-predicted structures, it generates candidate binders given a target structure and preferred binding sites. Across seven tested targets (including VEGF-A and SC2RBD), it achieved higher experimental success rates and best affinities 3 to 300 times better than prior methods; for BHRF1, 88% of candidates bound successfully in wet-lab tests. Francis Crick Institute groups confirmed some SC2RBD binders prevent SARS-CoV-2 from infecting cells.

## Practical use

Protein design and experimental biology researchers can assess the reported performance benchmarks and wet-lab validation workflow for potential use in drug discovery, biosensors, and related directions.

## Evidence and limitations

Results were validated in wet-lab experiments on seven targets only; the system failed to design successful binders for an eighth target, TNFɑ. Strong binding is only the first step toward practical applications, and the blog notes substantial bioengineering obstacles remain, with no clinical results involved.

[Source](https://deepmind.google/blog/alphaproteo-generates-novel-proteins-for-biology-and-health-research)
