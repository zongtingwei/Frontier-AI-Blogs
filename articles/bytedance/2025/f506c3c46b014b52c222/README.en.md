# Elucidating the Design Space of Multimodal Protein Language Models

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/a3974636fc707922c15dbd6225ffd5e806e877f6ebbee179f99f460396bd6139.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-12

This technical report on improving DPLM-2 systematically maps the design space of structure-token-based multimodal protein language models, identifying two bottlenecks: information loss from structure tokenization (LFQ quantization raises reconstruction RMSD from 1.31 to 1.98) and language models' very poor prediction of index-style structure tokens (0.0864 accuracy on CAMEO 2022 vs. 0.7720 at bit level). Improvements include a lightweight ResDiff diffusion module to recover quantization residuals, bit-level supervision replacing index-level classification, pair representations with geometry-aware modules (GeoDPLM), representation alignment (REPA targeting ESMFold), flow matching for direct data-space sampling, and exploration of multimer data with position offsets and glycine linkers. Combining these designs on the 650M-parameter DPLM-2 lowers folding RMSD on a PDB test set from 5.52 to 2.36 with a 0.9270 TM-score, exceeding the 3B-parameter ESMFold baseline, while notably improving generation diversity and inverse folding; the report also analyzes orthogonality and training costs (e.g., triangle attention slows training 3.9–6.8x) and recommends a Geo + bit-level middle-ground setup.

## Practical use

Provides an ablation-validated design checklist for building or improving structure-tokenized multimodal protein language models: the applicability conditions and costs of bit-level supervision, residual recovery, geometric modules, REPA, and multimer data handling are quantified, guiding model selection and training configuration and avoiding ineffective investment in reconstruction accuracy.

## Evidence and limitations

Results are limited to models of at most 3B parameters and structure benchmarks like PDB/CAMEO, with scalability to larger scales unverified; methods still rely on discrete structure tokens and backbone representations without explicit physical constraints, and atomic-level accuracy is not fully resolved. The multimer dataset is small (~11.6k training proteins), limiting generalization, and all evidence is computational metrics with no wet-lab or functional validation.

[Source](https://arxiv.org/pdf/2504.11454)
