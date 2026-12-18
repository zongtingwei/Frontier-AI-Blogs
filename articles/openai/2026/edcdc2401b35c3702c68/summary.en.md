---
article_id: edcdc2401b35c3702c68
source_content_hash: e685a728a7d1ba1162da3f58a71a92d60f147ea2bd8c02f0a1f2785309b1ea47
source_summary_hash: cc73a78c3bef46913a7129a45b7b9c6dfbde9c3a50c21fe7a8baf3b1948b19ff
generated_at: '2026-12-18T01:58:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: physicians established diagnoses in 18 cases—an additional diagnostic
  yield of 4.8% after earlier analysis by specialists
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:30+00:00'
  input_hash: 34965470cee7af2b097294047886f79e7e686b7aaa96f179a2b5f48543054f68
---

# Using AI to help physicians diagnose rare genetic diseases affecting children

Researchers from Boston Children's Hospital's Manton Center, Harvard, and OpenAI used OpenAI o3 Deep Research to retrospectively reanalyze 376 previously unsolved de-identified clinical and genomic pediatric cases, producing candidate explanations with evidence chains. After expert review under the ACMG/AMP framework, additional testing, and confirmation in CLIA-certified labs, 18 cases received diagnoses—a 4.8% diagnostic yield gain over prior specialist analysis. Published June 18, 2026 in NEJM AI, the study includes one early-onset psychosis case where the model inferred a 22q11.2 deletion not listed in the input data, later confirmed by follow-up sequencing.

## Practical use

Readers learn how to design an expert-led periodic genomic reanalysis workflow: how case packets are assembled (HPO terms, variant filtering tables), how the pipeline was validated on 51 known-diagnosis cases (48 correct), and how model confidence scores help experts rank candidates—useful for rare disease reanalysis research or clinical teams building similar processes.

## Evidence and limitations

The model diagnosed no patients and made no clinical decisions; all diagnoses were made by clinical experts through review, testing, and clinical confirmation, and the study does not recommend using OpenAI models to diagnose disease or support related products for diagnosis. The study was retrospective, the cohort heterogeneous, reviewers were not blinded to model confidence, and time savings, costs, false-positive workload, care impact, and structural variants, repeat expansions, deep intronic variants, and mosaicism were not measured or systematically assessed; self-reported confidence scores are not calibrated probabilities, the early-onset psychosis cohort was only 15 cases with wide confidence intervals, and the S1PR1–vitiligo link and HSPB8/CDK13 phenotype expansions require further experimental validation.

[Source](https://openai.com/index/diagnose-rare-childhood-diseases)
