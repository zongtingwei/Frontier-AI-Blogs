# AlphaGenome 2: Deciphering how cells read DNA to better understand disease

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-11

DeepMind released AlphaGenome 2, a next-generation DNA sequence model with a conditional architecture that takes DNA sequence plus tissue, cell type, or state as input to predict variant effects on gene expression, histone modifications, chromatin accessibility, and DNA methylation. It was trained on over 107 million cell profiles spanning 68 tissues and identified nearly twice as many causal variants as the previous generation on the TenK10K dataset (30% vs 16%). The model can also adapt directly to new single-cell RNA-seq data without retraining, for example distinguishing variant effects between activated and resting T cells in a COVID-19 mRNA vaccine study.

## Practical use

Researchers can use the model to predict variant effects by specific cell type, bridge the gap between GWAS association signals and target genes and acting cells, and narrow candidate pathogenic variants with precomputed variant scores to help prioritize wet-lab experiments. Non-commercial research is available via the AlphaGenome API; commercial use is in private preview on Google Cloud.

## Evidence and limitations

Performance is based on computational reproductions using the TenK10K immune-cell dataset and cases such as IBD and COVID-19, i.e., computational predictions rather than wet-lab validation. The tool is explicitly research-use only and has not been clinically or diagnostically validated or approved.

[Source](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease)
