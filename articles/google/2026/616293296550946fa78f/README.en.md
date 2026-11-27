# From spectrum to structure: Identifying molecules with Mass Spec Skills for Google Antigravity

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-25

The blog introduces Mass Spec Skills for Google Antigravity, which combines Gemini's chemical reasoning with public mass spectrometry tools like SIRIUS and MAGMa and database queries such as PubChem to automate tandem MS/MS library searching, molecular formula inference, candidate structure ranking, and fragment validation. On 100 MoNA Enamine benchmark spectra, the skills brought exact identification rates of about 97% for three models (including the lightweight Gemini 3.8 Flash), while generated tokens per round dropped by roughly a fifth to nearly fourfold.

## Practical use

Readers learn a full agent-driven workflow, via natural language, for spectrum preprocessing, formula inference, isomer ranking, and fragment evidence reporting, suited to batch annotation of unknown spectra in metabolomics, natural products, and drug discovery; an example shows validation via a diagnostic urea-bond neutral loss that ruled out a high-scoring wrong candidate.

## Evidence and limitations

The accuracy figures come from the company's own evaluation on 100 compounds with reference spectra, so results are self-reported; the lightweight model matching that accuracy is limited to this benchmark. Mirror molecules, some isomers, and novel molecules absent from databases cannot be confirmed from LC-MS/MS spectra alone and require other measurements such as retention time, ion mobility, or NMR.

[Source](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
