---
article_id: 0473ec8258ca80a9c907
source_content_hash: 539a9519d76c276eb73fd5f1f72eadbc342a1eb90f8b8ab09c30ca63eeda0466
source_summary_hash: 698398ce441a13ced399b741715a0ebc8d879c921b897386e1582041e5a74b4f
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The answer-changing ambient correction is the subtraction of ambient
  contribution from CXCL10,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:02+00:00'
  input_hash: 8429d16e7172a81715aa40e650cc35d01b465086d5423355e97c120ef24ad389
---

# GeneBench-Pro report: Estimating activated-monocyte eQTLs after ambient RNA correction

Using simulated data from 24 donors, 588 cells, and five genes, the report estimates the per-allele log expression-rate ratio of CXCL10 in activated monocytes and illustrates cascading bias when ambient RNA contaminates both target expression and state markers while technical groups are confounded with genotype. The reference workflow estimates the ambient expression profile from empty droplets, uses HBB under an assumption of zero endogenous expression to estimate and subtract each cell’s contamination, identifies activated cells with a combined IFI6, ISG15, and LST1 score, recovers two non-overlapping technical groups from donor-average contamination fractions, aggregates corrected activated-cell counts by donor, and fits a Poisson model with log total UMI as an offset and technical group as a covariate, yielding −0.599956 rather than the generating parameter of −0.65. Ablations yield −0.374 when retaining raw target counts, −0.366 when omitting technical group, and −0.090 when omitting the exposure offset; raw markers with their own scale-appropriate threshold of 2.5 still yield −0.590 within tolerance, whereas incorrectly applying the corrected-score threshold of 1.2 yields −0.477, indicating that target decontamination and scale-consistent state identification matter more than requiring correction of every marker.

## Practical use

The case supports diagnostic and sensitivity-check design for single-cell eQTL analysis by clarifying the roles of empty droplets, contamination proxies, state markers, donor-level aggregation, and exposure adjustment. It also shows why routine covariates such as age and sex cannot substitute for identifiable technical confounders in the data.

## Evidence and limitations

The report describes a simulated case, so claims of real experiments in the embedded prompt are not evidence of experimental provenance; zero endogenous HBB expression and clearly separated contamination groups are conditions specific to this example. The public target is a finite-sample estimate with a tolerance of ±0.050, not validation of a biological causal effect; corrected counts may be non-integers, the Poisson model is interpreted here as a log-link estimating equation, and similar cell-level point estimates do not justify treating cells as independent donors.

[Source](https://cdn.openai.com/pdf/genebench-pro/activated-monocyte-eqtl-ambient-rna-correction.pdf)
