---
article_id: 043fc882231784524c61
source_content_hash: ecbf4116ac241845ff3c0c537380e712bbffd2cdd0a5e958894fbe71c718ba55
source_summary_hash: 416aac0933f05b45b7409978b9f373fd3b7107cd62e7f4b188535339ee80a4a4
generated_at: '2026-11-13T15:23:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: On ¹H, Opus 4.7 has an MAE of 0.079 ppm, the lowest of any tool tested
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: 5ea313eb3d7b788f88d7266e62b3f8f45133b45fc0f60621d7b60254d8b21d43
---

# Evaluating Claude Opus 4.7 on NMR Prediction and Structure Elucidation

The report compares Claude Opus 4.7, Opus 4.6, Sonnet 4.6, ChemDraw, and MestReNova on NMR analysis: the forward task uses 20 compounds across four scaffold classes manually selected from ChemRxiv preprints to predict ¹H and ¹³C chemical shifts, splitting patterns, and J couplings from SMILES, with three runs per compound for Claude and one for each conventional tool. Opus 4.7 achieved the lowest tested ¹H MAE at 0.079 ppm and a ¹³C MAE of 1.37 ppm, close to MestReNova's 1.48 ppm; the three Claude models had mean |ΔJ| values of approximately 0.5 Hz, with 80–84% of coupling pairs within ±0.5 Hz, compared with 1.9–2.0 Hz and 26–35% for conventional software. The inverse task comprised 15 NMR/HRMS structure-elucidation problems allowing up to three candidate SMILES per run: all eight simpler targets were recovered in all three attempts using only one-dimensional spectra and HRMS, while seven complex targets required starting-material SMILES, with four solved in all three attempts and three solved twice; the report suggests use in routine product confirmation and candidate-structure screening, based only on a small computational evaluation.

## Practical use

The report provides specific error, coupling, and coverage measures for comparing general-purpose models with specialized NMR software, informing product confirmation, preliminary regioisomer screening, peak-assignment checks, and decisions about additional two-dimensional spectra. Applications involving complex scaffolds should retain starting-material information.

## Evidence and limitations

The sample includes only 20 forward-task compounds and 15 inverse-task targets, making rankings indicative rather than definitive; slowly exchanging NH groups were sampled only in chloropyridazines, and solvents were limited to DMSO-d₆, CDCl₃, and D₂O. Two-dimensional experiments and stereochemistry were outside scope, some MestReNova ¹H metrics covered only 267/401 atoms and cannot be directly compared with full-coverage tools, and the report provides no wet-lab or independent external validation.

[Source](https://www-cdn.anthropic.com/07441e654ad3dfeb0cd090e9361511562825d012.pdf)
