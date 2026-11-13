---
article_id: 0476e95e2f2b73384989
source_content_hash: 814f07a6b380d6363b640a52ebf3b649ff2222e93ff23b7d14da9c558bc9782f
source_summary_hash: 267ce8ad99ba8811369e330a7a79654ebe6be9fc12db8e068b735d2e9faa3819
generated_at: '2026-11-13T15:24:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: AFR exon-deletion sensitivity is much lower than the EUR deletion sensitivity
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 6e1375e40e911db9f777d0843ef6fed44901c707ac2bbe1b66243901c3cc8c8f
---

# GeneBench-Pro Case Study: DRX1 Carrier-Screening Residual Risk

This GeneBench-Pro case study tests whether analysts can translate carrier-screening assay evidence into residual reproductive risk for autosomal-recessive DRX1 disease, using data from 800 screened adults (400 AFR and 400 EUR), a 500-row partner roster, and 13,196 target-level observations. Its three stages reduce target-level assay rows to reportable sample-level carrier classes (SNV A, DEL E10E11, FOUNDER H1), excluding segmental-duplication deletion mimics and merging two founder-marker rows; estimate ancestry-, batch-, and class-specific sensitivity and false-positive rates from 2,320 calibration controls, including lot A17 deletion sensitivity of only 0.520 in AFR versus 0.853 in EUR; and calculate posterior carrier risk for screen-negative AFR individuals while standardizing partner carrier frequency to the complete 500-row roster across 16 strata defined by ancestry, family history, collection site, and batch wave. Released reference values are carrier_frequency_afr=0.100298, carrier_frequency_eur=0.077298, residual_carrier_risk_afr_negative=0.039644, partner_carrier_frequency_full_roster=0.279249, and couple_reproductive_risk=0.002768, incorporating the 1/4 inheritance factor; approximately 30 ablation and shortcut comparisons show, for example, that ignoring deletion false positives inflates AFR frequency to 0.186808, while omitting batch-wave stratification reduces partner frequency to 0.141382.

## Practical use

The case provides a teaching and benchmarking example for genetic-screening analysis, demonstrating specificity deconvolution with independent calibration controls, marker-row merging based on founder-haplotype phase, and full-roster standardization for selective test completion. Its complete ablation table helps diagnose common analytical errors and their numerical consequences.

## Evidence and limitations

The task concerns released-data estimands under a simulated data-generating process, not parameters of a real clinical population. Findings are restricted to the report's targets, batches, and stratification structure, cannot be directly generalized to real DRX1 or other gene carrier-screening practice, and do not constitute clinical advice.

[Source](https://cdn.openai.com/pdf/genebench-pro/drx1-carrier-screening-residual-risk-cnv-pseudogene-calibration.pdf)
