---
article_id: edcdc2401b35c3702c68
source_content_hash: 3f7153389e34d38b07b90424fd411b0298ae04c519fd24403273641355bc4c88
source_summary_hash: bbbaf67c4d338aaaa1b831c69e344e7b9edef8e0da4a4d2e575638c47cacf535
generated_at: '2026-11-13T10:42:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The model did not diagnose any patient or make any clinical decision.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:49+00:00'
  input_hash: 44beba3b4d6f2789ca147da2162fa3195744cd8d9ca70ab109c0de6d36c0caee
---

# Using AI to help physicians diagnose rare genetic diseases affecting children

The article describes a retrospective study published in NEJM AI in which the research team used o3 Deep Research to reanalyze de-identified clinical and genomic data from 376 unresolved cases and generate candidate explanations with supporting evidence. After expert review, necessary additional testing, and clinical laboratory confirmation, physicians established diagnoses in 18 cases, a rate of 4.8%, including 7 that were re-findings of diagnoses already established elsewhere but missing from local records; the model itself made no diagnosis or clinical decision.

## Practical use

A research reference for periodic reanalysis of genetic cases: organizing phenotype, inheritance pattern, variant annotations, and literature into reviewable hypotheses, then confirming them through experts and clinical testing.

## Evidence and limitations

The cohort was heterogeneous and reviewers knew the model's confidence levels; time saved, cost, false-positive burden, and improvements in care were not measured. Novel mechanistic hypotheses still await experimental validation, and the results do not support autonomous diagnosis.

[Source](https://openai.com/index/diagnose-rare-childhood-diseases)
