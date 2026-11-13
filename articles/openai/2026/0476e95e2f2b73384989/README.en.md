# GeneBench-Pro Case Study: DRX1 Carrier-Screening Residual Risk

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/05097045111f7fee64ca4ac1d37cc232c06835978609a6d1825fe3d42642a55c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

This GeneBench-Pro case study tests whether analysts can translate carrier-screening assay evidence into residual reproductive risk for autosomal-recessive DRX1 disease, using data from 800 screened adults (400 AFR and 400 EUR), a 500-row partner roster, and 13,196 target-level observations. Its three stages reduce target-level assay rows to reportable sample-level carrier classes (SNV A, DEL E10E11, FOUNDER H1), excluding segmental-duplication deletion mimics and merging two founder-marker rows; estimate ancestry-, batch-, and class-specific sensitivity and false-positive rates from 2,320 calibration controls, including lot A17 deletion sensitivity of only 0.520 in AFR versus 0.853 in EUR; and calculate posterior carrier risk for screen-negative AFR individuals while standardizing partner carrier frequency to the complete 500-row roster across 16 strata defined by ancestry, family history, collection site, and batch wave. Released reference values are carrier_frequency_afr=0.100298, carrier_frequency_eur=0.077298, residual_carrier_risk_afr_negative=0.039644, partner_carrier_frequency_full_roster=0.279249, and couple_reproductive_risk=0.002768, incorporating the 1/4 inheritance factor; approximately 30 ablation and shortcut comparisons show, for example, that ignoring deletion false positives inflates AFR frequency to 0.186808, while omitting batch-wave stratification reduces partner frequency to 0.141382.

## Practical use

The case provides a teaching and benchmarking example for genetic-screening analysis, demonstrating specificity deconvolution with independent calibration controls, marker-row merging based on founder-haplotype phase, and full-roster standardization for selective test completion. Its complete ablation table helps diagnose common analytical errors and their numerical consequences.

## Evidence and limitations

The task concerns released-data estimands under a simulated data-generating process, not parameters of a real clinical population. Findings are restricted to the report's targets, batches, and stratification structure, cannot be directly generalized to real DRX1 or other gene carrier-screening practice, and do not constitute clinical advice.

[Source](https://cdn.openai.com/pdf/genebench-pro/drx1-carrier-screening-residual-risk-cnv-pseudogene-calibration.pdf)
