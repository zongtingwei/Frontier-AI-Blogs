# AlphaGenome 2: Deciphering how cells read DNA to better understand disease

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-11

AlphaGenome 2 takes megabase DNA sequences together with a tissue, cell type, or cell state as input and is trained on bulk and single-cell data from human and mouse, covering over 107 million cell profiles. It predicts gene expression, chromatin accessibility, and DNA methylation. According to the blog, on the TenK10K evaluation spanning 28 primary immune cell types it identified causal variants at 30% versus a 16% baseline, and gene effect direction at 43% versus 23%; the model can also characterize cell states from new single-cell expression data without retraining.

## Practical use

Can support prioritization of GWAS candidate variants, target genes, and relevant cell types, and use cross-modal prediction to fill in unmeasured molecular readouts when planning follow-up validation experiments.

## Evidence and limitations

The reported numbers are officially reported model evaluation results, with scope limited to the evaluation data and conditions; the IBD-related ETS2 case is a computational reproduction of prior findings, not new wet-lab or clinical validation. The model is research-only and not validated or approved for clinical or diagnostic use.

[Source](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease)
