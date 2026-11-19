---
article_id: ba0fcf4e325b4115c73c
source_content_hash: 29ecf9aabcfda8f2c5f3599139cb4651705ddec9919ce3770b76fb59ec159536
source_summary_hash: 2355376a47c4008c62573dcf177ec7c4d7d2b475456eb0beff12991396d91bf9
generated_at: '2026-11-19T03:46:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AlphaGenome 2 identifies nearly twice as many variants that change
  gene expression in cells
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:00+00:00'
  input_hash: 73db3fd31d8936f0b9d49ee8241e3a96f4b36c50886e1947120f09fe4e3bf9c2
---

# AlphaGenome 2: Deciphering how cells read DNA to better understand disease

DeepMind released AlphaGenome 2, a next-generation DNA sequence model with a conditional architecture that takes DNA sequence plus tissue, cell type, or state as input to predict variant effects on gene expression, histone modifications, chromatin accessibility, and DNA methylation. It was trained on over 107 million cell profiles spanning 68 tissues and identified nearly twice as many causal variants as the previous generation on the TenK10K dataset (30% vs 16%). The model can also adapt directly to new single-cell RNA-seq data without retraining, for example distinguishing variant effects between activated and resting T cells in a COVID-19 mRNA vaccine study.

## Practical use

Researchers can use the model to predict variant effects by specific cell type, bridge the gap between GWAS association signals and target genes and acting cells, and narrow candidate pathogenic variants with precomputed variant scores to help prioritize wet-lab experiments. Non-commercial research is available via the AlphaGenome API; commercial use is in private preview on Google Cloud.

## Evidence and limitations

Performance is based on computational reproductions using the TenK10K immune-cell dataset and cases such as IBD and COVID-19, i.e., computational predictions rather than wet-lab validation. The tool is explicitly research-use only and has not been clinically or diagnostically validated or approved.

[Source](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease)
