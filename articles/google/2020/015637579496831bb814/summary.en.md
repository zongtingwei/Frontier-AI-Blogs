---
article_id: 015637579496831bb814
source_content_hash: e71f9774a1ae3ef5189632fa397ff4acdcc8d85d9f4fc78e10006c3cc5e99c47
source_summary_hash: f415392a3c9fd681f83dd9b7d0b36230b8f8fe8888d59c0107c0e43d7d25925b
generated_at: '2026-11-16T11:30:06+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The performance of the model was similar on both datasets, suggesting
  the model could be useful
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:07+00:00'
  input_hash: 4016fda2abc3c7a9ecdec378f9de2d8446df955f4c9a681dcb3087325374e8f9
---

# Detecting signs of anemia from retinal photographs

The blog described research published in Nature Biomedical Engineering that combined de-identified UK Biobank retinal photographs with metadata such as age and self-reported sex to estimate hemoglobin and detect anemia using deep learning. Compared with metadata alone, anemia detection AUC increased from 74% to 88%; the model, developed primarily using data from people of Caucasian ancestry, performed similarly on an independent Asian dataset. Explanatory analyses suggested that the optic disc and surrounding blood vessels provided important information, pointing to potential use within existing eye screening programs.

## Practical use

Provides a research reference for extracting additional health information from existing retinal examinations, validating across populations, and interpreting the image regions important to a model.

## Evidence and limitations

AUC measures discrimination, not diagnostic accuracy or clinical benefit. Similar performance on an independent dataset does not establish suitability for every population, and the source did not demonstrate that the method could replace blood tests or improve treatment outcomes.

[Source](https://blog.google/innovation-and-ai/technology/health/anemia-detection-retina)
