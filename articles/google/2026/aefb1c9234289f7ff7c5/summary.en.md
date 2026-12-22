---
article_id: aefb1c9234289f7ff7c5
source_content_hash: 85b8faef92818dc35dbad0e9fd326f1d2b368408510a196337616366987369f1
source_summary_hash: 40d8f102c5773babb4ec4b496abc69c8a37ea96ce40e17ca364c63084dc08e9c
generated_at: '2026-12-22T05:58:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Trained on more than 564 million cell states, CellGemma predicts how
  cells react across four major types of biological interventions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:45+00:00'
  input_hash: 069c216160b827ab834819df38c4cd635acbb795060bddc5a301beb6904e5c1c
---

# CellGemma: Predicting cell responses to help accelerate cancer research

Google DeepMind introduces CellGemma, an open-source foundation model built on the Gemma 4 E4B architecture that predicts how human cells respond to small molecules, cytokines, CRISPR perturbations, and real patient treatment data. It was trained on over 564 million cell states, uses nearly 20,000 whole-gene dedicated tokens to represent 'cell sentences,' and only outputs genes predicted to be up- or down-regulated relative to the average response. One-sixth the size of last year's 27B model, it runs locally on a single modern workstation GPU, and the company says it is the only model in research to beat the population average across all 32 benchmark evaluations. Working with academic partners, the team used ~20,000-genome-wide screens and 15,000 drug-chemistry screens plus over a million virtual simulations to find candidates that raise GPNMB expression in tumor cells; in thyroid cancer cell lines with low or no GPNMB, some drugs did increase GPNMB protein, and pre-treatment with these drugs followed by co-culture with human GPNMB CAR T cells cleared tumor cells, which CAR T alone could not. The model is released under the Apache 2.0 license.

## Practical use

Researchers can learn how to use the model for virtual screening of drugs and gene targets, predicting interactions of gene perturbation combinations and prioritizing lab validation; it is available via Hugging Face, Google Colab, and Google AI Studio, with a form for expressing collaboration interest.

## Evidence and limitations

The CAR T results come from lab proof-of-concept co-culture in thyroid cancer cell lines and are not yet clinically validated; benchmark performance, signal magnitudes, and drug-sensitization effects are as reported in the blog, and real-world applicability and efficacy require independent verification.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma)
