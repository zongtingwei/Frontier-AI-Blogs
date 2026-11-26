# From spectrum to structure: Identifying molecules with Mass Spec Skills for Google Antigravity

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-25

The blog introduces Mass Spec Skills, a set of mass spectrometry domain skills for Google Antigravity that combines Gemini's chemical reasoning with community open-source MS tools and public chemistry database queries. Starting from tandem mass spectra (MS/MS), it performs library search, molecular formula inference, candidate structure scoring, and fragmentation pathway validation. On a benchmark of 100 spectra from the MoNA Enamine REAL collection, adding the Skills brought three models (Gemini 3.8 Flash, 4 Argon, 4 Carbon) to roughly 97% accurate identification each, with the lightweight model matching the frontier models and significantly reducing tokens per turn. In a worked example, the agent used SIRIUS to infer the molecular formula, ranked 845 PubChem isomers, filtered out high-scoring mismatches via a urea bond neutral loss, and pinned down CID 137835447.

## Practical use

Shows how to automatically interpret unannotated MS/MS spectra with an agent workflow, covering library search, formula confirmation, isomer ranking, and fragmentation evidence reporting, plus how tools like SIRIUS and MAGMa are combined at each step. Useful as a hands-on reference for researchers needing to batch-annotate metabolomics or natural product spectra.

## Evidence and limitations

The benchmark covers only 100 compounds that already have reference spectra in public libraries, and results are officially self-reported; the >90% structure prediction accuracy came from an internal evaluation by their partner without independent verification. Mirror molecules, certain close isomers, and molecules absent from libraries cannot be distinguished or confirmed from LC-MS/MS spectra alone and require supplementary measurements such as chromatographic retention time, ion mobility, or NMR.

[Source](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
