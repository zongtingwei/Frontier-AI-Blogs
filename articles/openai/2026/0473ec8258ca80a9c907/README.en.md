# GeneBench-Pro report: Estimating activated-monocyte eQTLs after ambient RNA correction

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/1d18cbb9f63d288fc8ffb41a5901e0f1f97d06fcc63b25415e69dca0fa823e77.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

Using simulated data from 24 donors, 588 cells, and five genes, the report estimates the per-allele log expression-rate ratio of CXCL10 in activated monocytes and illustrates cascading bias when ambient RNA contaminates both target expression and state markers while technical groups are confounded with genotype. The reference workflow estimates the ambient expression profile from empty droplets, uses HBB under an assumption of zero endogenous expression to estimate and subtract each cell’s contamination, identifies activated cells with a combined IFI6, ISG15, and LST1 score, recovers two non-overlapping technical groups from donor-average contamination fractions, aggregates corrected activated-cell counts by donor, and fits a Poisson model with log total UMI as an offset and technical group as a covariate, yielding −0.599956 rather than the generating parameter of −0.65. Ablations yield −0.374 when retaining raw target counts, −0.366 when omitting technical group, and −0.090 when omitting the exposure offset; raw markers with their own scale-appropriate threshold of 2.5 still yield −0.590 within tolerance, whereas incorrectly applying the corrected-score threshold of 1.2 yields −0.477, indicating that target decontamination and scale-consistent state identification matter more than requiring correction of every marker.

## Practical use

The case supports diagnostic and sensitivity-check design for single-cell eQTL analysis by clarifying the roles of empty droplets, contamination proxies, state markers, donor-level aggregation, and exposure adjustment. It also shows why routine covariates such as age and sex cannot substitute for identifiable technical confounders in the data.

## Evidence and limitations

The report describes a simulated case, so claims of real experiments in the embedded prompt are not evidence of experimental provenance; zero endogenous HBB expression and clearly separated contamination groups are conditions specific to this example. The public target is a finite-sample estimate with a tolerance of ±0.050, not validation of a biological causal effect; corrected counts may be non-integers, the Poisson model is interpreted here as a log-link estimating equation, and similar cell-level point estimates do not justify treating cells as independent donors.

[Source](https://cdn.openai.com/pdf/genebench-pro/activated-monocyte-eqtl-ambient-rna-correction.pdf)
