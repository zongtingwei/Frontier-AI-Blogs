---
article_id: fb047440482edfff4255
source_content_hash: 0fbf4efdfdcc87a87c675a7e011b1cd80b7fc27cdde36e467ead929bded99d7a
source_summary_hash: 28177f4153a461c7e55d1c793bf2546115ed28a8c508abcffd7493cf1ecc2e83
generated_at: '2026-11-16T15:49:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: one component at 4.34 min carrying 96.4% of the UV area summed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 0f7cdef0ba2dc6e25645f0b2ead0bd9693e75b64e39ad0c1dd2257bdd055ddcd
---

# Automated processing of raw NMR and LC-MS data with Claude Opus 5 on Claude Science

This technical report shows Claude Science (running Claude Opus 5) performing end-to-end processing of raw instrument files for a routine CRO QC sample. For ¹H NMR, starting from the FID and acqus header, it completed phase correction (ph0=61.6°), baseline correction, and pseudo-Voigt peak fitting in 23 minutes, producing a table of 18 signals totaling 19.8 H and proactively suggesting a D₂O exchange experiment; its built-in audit caught a contradiction between a heading and the data in the exchange spectrum, self-correcting to 'two regions disappeared, not four', and matched the CRO operator's integrable regions to within 0.08 H. For LC-MS, given only the vendor's lcd file (an OLE2 container) with no existing parser, it inferred the binary layout and delivered chromatograms, mass spectra, UV spectra, and a reusable reader in 19 minutes; validation included reproducing the vendor-stored TIC integer-by-integer from summed ion intensities across 2,664 scans, byte-exact consumption of 3,751 PDA blocks, a main component at 4.34 min with 96.4% UV area (98.8% by the CRO's seven-peak convention), and ions assigned as [M+H]⁺ 505 and [M−H]⁻ 503, converging on a nominal mass of 504 Da. The two sessions ran independently in parallel, and the report argues the same pipeline scales to batch concurrent processing.

## Practical use

Demonstrates a fully verifiable pipeline going directly from FID and vendor binary files to phased spectra, peak tables, exchange analysis, and purity numbers, including built-in audit-based error correction and interaction by annotating points on plots (answered from underlying data within 29 seconds). It is a useful workflow reference for labs needing batch-automated QC data processing.

## Evidence and limitations

Results are based on a single CRO sample and are a vendor-reported demonstration, not an independent benchmark. The single-quadrupole LC-MS yields only nominal mass, the intensity-to-mAU scaling was inferred rather than documented, the vendor 'Max Plot' stream was not decoded and absorbance was recomputed from the validated matrix, the purity difference (96.4% vs 98.8%) stems from different peak-set choices, and one region's integration was incomparable due to overlap with residual H₂O signal.

[Source](https://assets.claude.com/9f08da5189ac269b3242ca760de9823805c3f5f6.pdf)
