# GeneBench-Pro Case Study: Handling Winner's Curse and Residual Pleiotropy in LD-aware cis-MVMR

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/fdc06b6f69b570b0f91523c81ac3016030f2c04c42453b35c2b3a04a29a0c94d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

This GeneBench-Pro cis-Mendelian randomization drug-target validation case supplies screening and holdout association summaries for neighboring proteins PROTA and PROTB, binary-disease association summaries, a European-ancestry locus LD reference matrix, and batched protein measurements, asking for each protein's direct disease log-odds effect per one usable within-batch SD increase in log10 concentration, conditional on the other protein. Simulated data contain 80 SNPs at one locus with R_jk=exp(−|xj−xk|/35000), a 1.60-fold winner's-curse multiplier for screening-significant SNPs, a degraded batch 3 with SD 2.5 times that of high-quality batches and control CV 0.314 versus 0.082/0.089, and a latent third protein introducing disease-only residual signals at 18 core SNPs; the reference workflow excludes the degraded batch using batch SD and control CV to obtain usable SDs of 0.2526/0.2017, aligns alleles, uses holdout effects to avoid winner's curse, jointly fits 40 instruments using LD-aware GLS, and iteratively prunes residual outlier clusters at |z|>2.5 before refitting. Final estimates are theta_PROTA=0.293155 and theta_PROTB=0.222073, with an absolute-error tolerance≤0.025; alongside the reference workflow and passing sensitivity analyses, the ablation table gives numerical results and failure points for 17 failed variants, including univariable MR (0.4486/0.4493), ignoring LD (0.2932/0.4432), and omitting unit conversion (1.2705/1.6570).

## Practical use

The report shows how individual analytical steps change cis-MVMR drug-target estimates, providing complete data-generation settings, reference code for batch-SD exclusion, allele flipping, LD-aware GLS, and residual pruning, plus numerical ablations. These materials support construction or review of summary-data MR benchmarks and diagnosis of failed shortcuts, including lead-variant-only analysis, F-statistic-only filtering, and two-region pruning.

## Evidence and limitations

The data are simulated with planted winner's-curse, degraded-batch, and third-protein residual structures, and the targets are attainable finite-sample estimates rather than nominal simulation parameters; the residual cutoff of 2.5 is an implementation choice, with cutoffs from 2.5 to 5 passing tolerance on this dataset and overly permissive cutoffs failing. GLS treats exposure betas as fixed, making this a summary-data IVW approximation rather than a full errors-in-variables model; Egger-type and MR-PRESSO-type robust alternatives both fail this benchmark's acceptance criteria, and the results do not validate the efficacy of real drug targets.

[Source](https://cdn.openai.com/pdf/genebench-pro/protein-drug-targets-linked-genetic-locus.pdf)
