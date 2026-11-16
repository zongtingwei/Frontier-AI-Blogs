# Making Claude a chemist

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-05

The blog compares three Claude models with ChemDraw and MestReNova on NMR prediction, using 20 compounds from preprints published after the models' training cutoff. Anthropic reports that Opus 4.7 achieved a mean error of 0.079 ppm for proton chemical shifts, carbon prediction errors close to MestReNova, and better matching of splitting patterns. On 15 reverse structure-elucidation problems with up to three candidate structures per attempt, it recovered the correct structure on every attempt for the 8 simpler problems, while the 7 harder ones required additional starting-material structures and some repeated attempts failed.

## Practical use

Provides a benchmark reference for using Claude to predict 1D NMR chemical shifts, splitting patterns, and coupling distances, and to generate candidate structures from molecular formulas; useful for designing human-review workflows and larger comparative tests against chemistry software.

## Evidence and limitations

This is an official small-sample model evaluation: only 20 compounds across four scaffold types for forward prediction and only 15 reverse problems—no new wet-lab validation or clinical outcomes. Complex reverse problems depended on starting-material hints, and success does not guarantee the correct structure ranked first; 2D NMR, stereochemistry, complex natural products, and solvents beyond DMSO-d6, CDCl3, and D2O were not assessed, so results may not generalize to other scaffolds or conditions.

[Source](https://www.anthropic.com/research/making-claude-a-chemist)
