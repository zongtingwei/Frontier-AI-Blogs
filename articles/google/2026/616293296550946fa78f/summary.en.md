---
article_id: 616293296550946fa78f
source_content_hash: afce103eb4e0e3103c4ba1fe2f92ad2af5c5e6c889ff52f0697b760881c60466
source_summary_hash: 84175771d2cf87e37ef1488eab21f9eecc426b342ec81f1f99fabfdee1bfaf7f
generated_at: '2026-11-27T02:36:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: With the Mass Spec Skills added, all three models identified and verified
  the exact molecule in around 97% of attempts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-27T02:37:38+00:00'
  input_hash: 51f68ed8f0e57a7993cc76f6aeb2106ff3e5f6f66670dc1a56f100dee02f088b
---

# From spectrum to structure: Identifying molecules with Mass Spec Skills for Google Antigravity

The blog introduces Mass Spec Skills for Google Antigravity, which combines Gemini's chemical reasoning with public mass spectrometry tools like SIRIUS and MAGMa and database queries such as PubChem to automate tandem MS/MS library searching, molecular formula inference, candidate structure ranking, and fragment validation. On 100 MoNA Enamine benchmark spectra, the skills brought exact identification rates of about 97% for three models (including the lightweight Gemini 3.8 Flash), while generated tokens per round dropped by roughly a fifth to nearly fourfold.

## Practical use

Readers learn a full agent-driven workflow, via natural language, for spectrum preprocessing, formula inference, isomer ranking, and fragment evidence reporting, suited to batch annotation of unknown spectra in metabolomics, natural products, and drug discovery; an example shows validation via a diagnostic urea-bond neutral loss that ruled out a high-scoring wrong candidate.

## Evidence and limitations

The accuracy figures come from the company's own evaluation on 100 compounds with reference spectra, so results are self-reported; the lightweight model matching that accuracy is limited to this benchmark. Mirror molecules, some isomers, and novel molecules absent from databases cannot be confirmed from LC-MS/MS spectra alone and require other measurements such as retention time, ion mobility, or NMR.

[Source](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity)
