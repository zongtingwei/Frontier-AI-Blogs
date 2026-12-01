---
article_id: 616293296550946fa78f
source_content_hash: d651d5ed524c17ef7bae0bbddb02049046a8082315b96c8886708e8da2932113
source_summary_hash: 663f64a4d2093cc104d21e7b5e0234ad50177e1b351729098e2d1106d1a8730c
generated_at: '2026-12-01T04:38:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: all three models identified and verified the exact molecule in around
  97% of attempts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:39:32+00:00'
  input_hash: a85bf6d4b4959824e38037c23da2dee2c9412f3fcf9503e09a0c4a6a0dfa049e
---

# From Spectrum to Structure: Identifying Molecules with Mass Spec Skills for Google Antigravity

The blog describes Google Antigravity's Mass Spec Skills, which combine Gemini's chemical reasoning with public mass spectrometry tools (matchms, SIRIUS, MAGMa, MetFrag, RDKit) and databases (PubChem, MoNA, GNPS) to automate spectral library searching, molecular formula inference, candidate structure ranking, and fragment verification. On a benchmark of 100 spectra from the Enamine REAL MS/MS collection in MoNA, all three models (including lightweight Gemini 3.8 Flash) achieved roughly 97% exact-match accuracy with the Skills enabled, while without network access or Skills each model scored below 4%. A negative-ion-mode MS/MS example illustrates scoring all 845 isomers in PubChem and verifying fragmentation pathways.

## Practical use

Helps mass spectrometry and metabolomics researchers drive end-to-end spectral interpretation via natural language, producing auditable candidate structure reports without requiring computational tool or programming expertise. Since even lightweight models match frontier-model accuracy, readers can adopt the staged workflow for routine spectral preprocessing, peak annotation, and isomer comparison.

## Evidence and limitations

Accuracy figures come from the vendor's own evaluation on 100 spectra with three attempts each, covering compounds retrievable from spectral libraries. Completely novel molecules without reference spectra cannot be retrieved or structurally confirmed—only molecular formulas and peak annotations are provided as a starting point; mirror-image molecules and some near-isomers require retention time, ion mobility, or NMR data to distinguish, and the >90% structure prediction accuracy is a partner's self-reported result on partial evaluations, not independently verified.

[Source](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
