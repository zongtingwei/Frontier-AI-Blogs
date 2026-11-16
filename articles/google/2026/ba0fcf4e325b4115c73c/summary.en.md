---
article_id: ba0fcf4e325b4115c73c
source_content_hash: 29c36f463151cc6bcc4fcb0fe015ab762a387234fc5e6c007e38c54759735a2c
source_summary_hash: 07de2a9c6a274ba9f939b0b2136cf153a73b67a2ccfe088a9977bc47c7d7dafc
generated_at: '2026-11-16T07:19:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Alongside the million-letter DNA sequence, it uses the target biological
  condition as input
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:06+00:00'
  input_hash: 21b7632e47c06a19627a475860fd1e134c9e8fff149e18640d5defc4dc9eb735
---

# AlphaGenome 2: Deciphering how cells read DNA to better understand disease

AlphaGenome 2 takes megabase DNA sequences together with a tissue, cell type, or cell state as input and is trained on bulk and single-cell data from human and mouse, covering over 107 million cell profiles. It predicts gene expression, chromatin accessibility, and DNA methylation. According to the blog, on the TenK10K evaluation spanning 28 primary immune cell types it identified causal variants at 30% versus a 16% baseline, and gene effect direction at 43% versus 23%; the model can also characterize cell states from new single-cell expression data without retraining.

## Practical use

Can support prioritization of GWAS candidate variants, target genes, and relevant cell types, and use cross-modal prediction to fill in unmeasured molecular readouts when planning follow-up validation experiments.

## Evidence and limitations

The reported numbers are officially reported model evaluation results, with scope limited to the evaluation data and conditions; the IBD-related ETS2 case is a computational reproduction of prior findings, not new wet-lab or clinical validation. The model is research-only and not validated or approved for clinical or diagnostic use.

[Source](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease)
