# How Claude is uplifting biomolecular modeling

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-17

Anthropic had a general research model optimize more than 30 open-source deep learning models for protein structure prediction, protein design, protein language models, and genomics: average speedups of about 4x with minimal precision loss, and bit-identical outputs at roughly 2x speedup. Its in-house FlashPairformer kernel for triangle attention averages 2.7–2.9x faster than NVIDIA cuEquivariance. A new low-memory 'Big' mode enables inference on systems with over 70,000 tokens on a single GPU node, successfully folding large molecular machines such as human mitochondrial complex I, TRiC, the proteasome, and bacterial ribosome. Combining these optimizations, three Claude models matched the in silico ipSAE binding scores of the earlier Mythos 5.1 campaign (which used ~100x more GPU time) on 16 targets using a single H200 and about $150 in GPU plus token costs; the optimized code is open-sourced.

## Practical use

Readers get open-source accelerated implementations of 30+ biomolecular models and the FlashPairformer kernel to cut compute costs for protein structure prediction and design, plus information on a protein design competition run with Adaptyv Bio that includes wet-lab validation and Claude and Modal compute rewards.

## Evidence and limitations

All speedup and design-quality figures are Anthropic-reported in silico (computational) results; while ipSAE scores are reportedly correlated with wet-lab binding, the blog reports no wet-lab validation of binder function, and structure-prediction results do not imply clinical efficacy in drug discovery. Predictions for very large systems (over 31,000 tokens) are not correct.

[Source](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
