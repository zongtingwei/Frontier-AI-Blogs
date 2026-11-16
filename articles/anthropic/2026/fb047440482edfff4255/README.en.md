# Automated processing of raw NMR and LC-MS data with Claude Opus 5 on Claude Science

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/1f1946b2b4379cfa10578f514b42f3b4fcd1dd3216e8ddca871cc7fa6eddc76e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-08-18

This technical report shows Claude Science (running Claude Opus 5) performing end-to-end processing of raw instrument files for a routine CRO QC sample. For ¹H NMR, starting from the FID and acqus header, it completed phase correction (ph0=61.6°), baseline correction, and pseudo-Voigt peak fitting in 23 minutes, producing a table of 18 signals totaling 19.8 H and proactively suggesting a D₂O exchange experiment; its built-in audit caught a contradiction between a heading and the data in the exchange spectrum, self-correcting to 'two regions disappeared, not four', and matched the CRO operator's integrable regions to within 0.08 H. For LC-MS, given only the vendor's lcd file (an OLE2 container) with no existing parser, it inferred the binary layout and delivered chromatograms, mass spectra, UV spectra, and a reusable reader in 19 minutes; validation included reproducing the vendor-stored TIC integer-by-integer from summed ion intensities across 2,664 scans, byte-exact consumption of 3,751 PDA blocks, a main component at 4.34 min with 96.4% UV area (98.8% by the CRO's seven-peak convention), and ions assigned as [M+H]⁺ 505 and [M−H]⁻ 503, converging on a nominal mass of 504 Da. The two sessions ran independently in parallel, and the report argues the same pipeline scales to batch concurrent processing.

## Practical use

Demonstrates a fully verifiable pipeline going directly from FID and vendor binary files to phased spectra, peak tables, exchange analysis, and purity numbers, including built-in audit-based error correction and interaction by annotating points on plots (answered from underlying data within 29 seconds). It is a useful workflow reference for labs needing batch-automated QC data processing.

## Evidence and limitations

Results are based on a single CRO sample and are a vendor-reported demonstration, not an independent benchmark. The single-quadrupole LC-MS yields only nominal mass, the intensity-to-mAU scaling was inferred rather than documented, the vendor 'Max Plot' stream was not decoded and absorbance was recomputed from the validated matrix, the purity difference (96.4% vs 98.8%) stems from different peak-set choices, and one region's integration was incomparable due to overlap with residual H₂O signal.

[Source](https://assets.claude.com/9f08da5189ac269b3242ca760de9823805c3f5f6.pdf)
