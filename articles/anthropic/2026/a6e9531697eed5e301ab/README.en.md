# Making Claude a chemist

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-05

The article compares three Claude models with ChemDraw and MestReNova on 1D NMR prediction for 20 compounds: Opus 4.7 achieved a mean error of 0.079 ppm for hydrogen chemical shifts, produced carbon predictions close to MestReNova, and performed better on some peak-shape and coupling-distance tasks. In reverse structure elucidation, with up to three candidates proposed per run, all eight simpler targets recovered the correct structure across repeated runs, while the seven complex targets additionally received starting-material structure hints. Anthropic positions the results as preliminary evidence for assisting chemists' routine analysis.

## Practical use

A research reference for evaluating general-purpose models assisting NMR elucidation, covering per-peak matching error, repeated-run stability, and the extra information complex targets require, which can inform larger-scale validation.

## Evidence and limitations

Forward prediction covered only 20 compounds across four scaffold types, and reverse elucidation only 15 problems; complex problems relied on starting-material hints, and the correct structure appearing among candidates is not the same as a top-ranked hit. 2D NMR, stereochemistry, complex natural products, and multiple solvents were not evaluated, and the results cannot replace experimental confirmation.

[Source](https://www.anthropic.com/research/making-claude-a-chemist)
