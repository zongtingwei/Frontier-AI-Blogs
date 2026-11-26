---
article_id: 616293296550946fa78f
source_content_hash: ea1f4c037f51e588aa0ebdd6babc338b3f62c5ecc1ab5545ab46d74326d8268f
source_summary_hash: 856503e8014131a773a92e75050a26c2368dd3a5823816f5ff02605489ce9c83
generated_at: '2026-11-26T01:31:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: around 97% of attempts, with the lightweight model matching the frontier
  models' accuracy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-26T01:32:34+00:00'
  input_hash: 9e893a9c51a37cbee77a6e7353519f47fe1eca266ea7c43e8fb108b2221dbfee
---

# From spectrum to structure: Identifying molecules with Mass Spec Skills for Google Antigravity

The blog introduces Mass Spec Skills, a set of mass spectrometry domain skills for Google Antigravity that combines Gemini's chemical reasoning with community open-source MS tools and public chemistry database queries. Starting from tandem mass spectra (MS/MS), it performs library search, molecular formula inference, candidate structure scoring, and fragmentation pathway validation. On a benchmark of 100 spectra from the MoNA Enamine REAL collection, adding the Skills brought three models (Gemini 3.8 Flash, 4 Argon, 4 Carbon) to roughly 97% accurate identification each, with the lightweight model matching the frontier models and significantly reducing tokens per turn. In a worked example, the agent used SIRIUS to infer the molecular formula, ranked 845 PubChem isomers, filtered out high-scoring mismatches via a urea bond neutral loss, and pinned down CID 137835447.

## Practical use

Shows how to automatically interpret unannotated MS/MS spectra with an agent workflow, covering library search, formula confirmation, isomer ranking, and fragmentation evidence reporting, plus how tools like SIRIUS and MAGMa are combined at each step. Useful as a hands-on reference for researchers needing to batch-annotate metabolomics or natural product spectra.

## Evidence and limitations

The benchmark covers only 100 compounds that already have reference spectra in public libraries, and results are officially self-reported; the >90% structure prediction accuracy came from an internal evaluation by their partner without independent verification. Mirror molecules, certain close isomers, and molecules absent from libraries cannot be distinguished or confirmed from LC-MS/MS spectra alone and require supplementary measurements such as chromatographic retention time, ion mobility, or NMR.

[Source](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
