---
article_id: a6e9531697eed5e301ab
source_content_hash: 236020140ec341106c42cbac2dc4db80fbfc1b894e52efb7e3fe039734b7fa1e
source_summary_hash: 2bdea32441030729fb717ed11af314c593e1d8d13a60c3cb4fba3f4b9c0e487b
generated_at: '2026-11-16T06:35:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Opus 4.7 recovered all eight simpler structures on every attempt from
  spectra and formula alone.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:03+00:00'
  input_hash: 8a0f6224392c02cd381a6164301a63146dfc81e68deec1653e9e43de1c652b3e
---

# Making Claude a chemist

The blog compares three Claude models with ChemDraw and MestReNova on NMR prediction, using 20 compounds from preprints published after the models' training cutoff. Anthropic reports that Opus 4.7 achieved a mean error of 0.079 ppm for proton chemical shifts, carbon prediction errors close to MestReNova, and better matching of splitting patterns. On 15 reverse structure-elucidation problems with up to three candidate structures per attempt, it recovered the correct structure on every attempt for the 8 simpler problems, while the 7 harder ones required additional starting-material structures and some repeated attempts failed.

## Practical use

Provides a benchmark reference for using Claude to predict 1D NMR chemical shifts, splitting patterns, and coupling distances, and to generate candidate structures from molecular formulas; useful for designing human-review workflows and larger comparative tests against chemistry software.

## Evidence and limitations

This is an official small-sample model evaluation: only 20 compounds across four scaffold types for forward prediction and only 15 reverse problems—no new wet-lab validation or clinical outcomes. Complex reverse problems depended on starting-material hints, and success does not guarantee the correct structure ranked first; 2D NMR, stereochemistry, complex natural products, and solvents beyond DMSO-d6, CDCl3, and D2O were not assessed, so results may not generalize to other scaffolds or conditions.

[Source](https://www.anthropic.com/research/making-claude-a-chemist)
