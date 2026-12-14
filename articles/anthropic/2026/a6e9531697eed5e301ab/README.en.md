# Making Claude a Chemist: NMR Prediction and Structure Elucidation Evaluation

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-05

Anthropic released its first chemistry white paper, with chemist David Kamber testing Claude on NMR spectra. In forward prediction, Opus 4.7, Opus 4.6, and Sonnet 4.6 were compared against ChemDraw and MestReNova on 20 compounds from ChemRxiv preprints published after the models' training cutoff: Opus 4.7 averaged ±0.079 ppm error for proton spectra and ±1.37 ppm for carbon spectra, roughly on par with MestReNova (±1.48 ppm), and was better at peak splitting and sub-peak spacing (error within 0.5 Hz about 80% of the time vs. 26–35% for the competitor tools). In reverse elucidation, Opus 4.7 recovered all 8 simpler structures from molecular formula and 1D NMR data alone across 15 problems, and for the 7 harder targets, most attempts gave the correct structure when starting-material hints were provided.

## Practical use

Chemists can gauge how accurate general-purpose models actually are at 1D NMR peak prediction and spectrum-to-structure elucidation, and decide whether to replace or supplement routine ChemDraw/MestReNova workflows; the evaluation protocol (post-cutoff sample selection, averaged multiple runs, ppm tolerances) is a useful template for similar benchmarks.

## Evidence and limitations

This is Anthropic's self-reported evaluation with small samples (20 compounds across 4 scaffold classes for prediction, 15 problems for elucidation), and the authors state conclusions are indicative rather than precise; the hardest targets required starting-material hints or the model may not converge. Coverage excluded 2D experiments (COSY, HSQC, HMBC), stereochemistry, complex natural products; active NH heteroaromatics were tested only via chloropyridazines, and solvents were limited to DMSO-d₆, CDCl₃, and D₂O. The results are not sufficient basis for confirming chemical structures.

[Source](https://www.anthropic.com/research/making-claude-a-chemist)
