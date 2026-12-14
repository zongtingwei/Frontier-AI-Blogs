---
article_id: a6e9531697eed5e301ab
source_content_hash: 90ece147f276f99ce697630427c8ffb757aec13a91c72e9c4c344acfd1cedadd
source_summary_hash: 89e96a08d35977e0ba9278b310c0734fe10a3523cda353b199d652d56251ae6a
generated_at: '2026-12-14T12:41:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We measured three Claude models (Opus 4.7, Opus 4.6, Sonnet 4.6) against
  ChemDraw
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:19+00:00'
  input_hash: 616005460a3328673b6ffc4619b8d87c08b0f17f73b543034e4f1be73bce2e4e
---

# Making Claude a Chemist: NMR Prediction and Structure Elucidation Evaluation

Anthropic released its first chemistry white paper, with chemist David Kamber testing Claude on NMR spectra. In forward prediction, Opus 4.7, Opus 4.6, and Sonnet 4.6 were compared against ChemDraw and MestReNova on 20 compounds from ChemRxiv preprints published after the models' training cutoff: Opus 4.7 averaged ±0.079 ppm error for proton spectra and ±1.37 ppm for carbon spectra, roughly on par with MestReNova (±1.48 ppm), and was better at peak splitting and sub-peak spacing (error within 0.5 Hz about 80% of the time vs. 26–35% for the competitor tools). In reverse elucidation, Opus 4.7 recovered all 8 simpler structures from molecular formula and 1D NMR data alone across 15 problems, and for the 7 harder targets, most attempts gave the correct structure when starting-material hints were provided.

## Practical use

Chemists can gauge how accurate general-purpose models actually are at 1D NMR peak prediction and spectrum-to-structure elucidation, and decide whether to replace or supplement routine ChemDraw/MestReNova workflows; the evaluation protocol (post-cutoff sample selection, averaged multiple runs, ppm tolerances) is a useful template for similar benchmarks.

## Evidence and limitations

This is Anthropic's self-reported evaluation with small samples (20 compounds across 4 scaffold classes for prediction, 15 problems for elucidation), and the authors state conclusions are indicative rather than precise; the hardest targets required starting-material hints or the model may not converge. Coverage excluded 2D experiments (COSY, HSQC, HMBC), stereochemistry, complex natural products; active NH heteroaromatics were tested only via chloropyridazines, and solvents were limited to DMSO-d₆, CDCl₃, and D₂O. The results are not sufficient basis for confirming chemical structures.

[Source](https://www.anthropic.com/research/making-claude-a-chemist)
