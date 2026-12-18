# Using AI to help physicians diagnose rare genetic diseases affecting children

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

Researchers from Boston Children's Hospital's Manton Center, Harvard, and OpenAI used OpenAI o3 Deep Research to retrospectively reanalyze 376 previously unsolved de-identified clinical and genomic pediatric cases, producing candidate explanations with evidence chains. After expert review under the ACMG/AMP framework, additional testing, and confirmation in CLIA-certified labs, 18 cases received diagnoses—a 4.8% diagnostic yield gain over prior specialist analysis. Published June 18, 2026 in NEJM AI, the study includes one early-onset psychosis case where the model inferred a 22q11.2 deletion not listed in the input data, later confirmed by follow-up sequencing.

## Practical use

Readers learn how to design an expert-led periodic genomic reanalysis workflow: how case packets are assembled (HPO terms, variant filtering tables), how the pipeline was validated on 51 known-diagnosis cases (48 correct), and how model confidence scores help experts rank candidates—useful for rare disease reanalysis research or clinical teams building similar processes.

## Evidence and limitations

The model diagnosed no patients and made no clinical decisions; all diagnoses were made by clinical experts through review, testing, and clinical confirmation, and the study does not recommend using OpenAI models to diagnose disease or support related products for diagnosis. The study was retrospective, the cohort heterogeneous, reviewers were not blinded to model confidence, and time savings, costs, false-positive workload, care impact, and structural variants, repeat expansions, deep intronic variants, and mosaicism were not measured or systematically assessed; self-reported confidence scores are not calibrated probabilities, the early-onset psychosis cohort was only 15 cases with wide confidence intervals, and the S1PR1–vitiligo link and HSPB8/CDK13 phenotype expansions require further experimental validation.

[Source](https://openai.com/index/diagnose-rare-childhood-diseases)
