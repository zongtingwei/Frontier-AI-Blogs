# GeneBench-Pro Case Study: Distinguishing lncRNA Transcript Dependency from Local-locus Effects

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/a0a0e124d546c9cd6667246ed98e4c2fcaeed8df914b6cb90bdc28a205d50e83.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

This GeneBench-Pro benchmark technical report examines whether the growth phenotype of the CRISPRi hit LINC473 reflects dependence on its RNA transcript or a local-locus effect involving the neighboring coding gene KIN1; the released data include counts for 80 pooled CRISPRi guides at day 0 and day 10 in three replicates, guide-level local expression measurements, 20 transcript-targeting CasRx follow-up records, and a mixed single-guide bridge experiment with 18 guides, with LINC473, KIN1, and related names serving as synthetic benchmark labels. The three-stage reference workflow removes six pairs of barcode-swapped counts using a 4×MAD residual diagnostic—without this step, the KIN1-mediated effect is −0.497747—then fits a local linear model with excess-GC and KIN1 promoter-core (≤42 bp) corrections, and finally uses bridge-estimated plate offsets (δA=−0.073999, δB=−0.041003, δC=−0.013987) to calibrate CasRx before a two-axis regression without an intercept. The reference results, lncrna_specific_lfc=−0.048012, neighbor_mediated_lfc=−0.638492, and advance_target=0, indicate a predominantly local-locus effect rather than transcript dependency; a complete ablation table shows how omitting any stage causes estimates to exceed numerical tolerances or reverses the decision.

## Practical use

The report explains how transcript dependency and local-locus effects can be confused when interpreting lncRNA CRISPRi screens, and quantifies the effects of barcode-swap QC, GC and promoter-core corrections, and cross-plate bridge calibration. Its ablation table provides a reference for designing and testing similar high-throughput screening analysis workflows.

## Evidence and limitations

All gene names are synthetic benchmark labels, and the data were constructed by a generator with a fixed RNG seed; the reference values are recoverable estimates rather than biological findings. This is a benchmark analysis exercise, and its results provide no evidence of efficacy or causality for any real gene.

[Source](https://cdn.openai.com/pdf/genebench-pro/crispr-target-validation-lncrna-transcript-or-genomic-locus.pdf)
