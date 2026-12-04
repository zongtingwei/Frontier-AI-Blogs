---
article_id: 62505e48c8fee93544ca
source_content_hash: cca950071dea36e32d02d64a650c7e59103e6beff32cee92180b1b9be54589e2
source_summary_hash: d8589d22018de78a5e8d35ea26d8eff30d571b66bd1bea93621eb63364abead7
generated_at: '2026-12-04T02:34:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: recovers 49% of the achievable biological signal on differential expression
  correlation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:35:22+00:00'
  input_hash: 9874d0f43e6486e99e53f0f43c5ed262358fae4814f9f74362d88fb7ef2d4746
---

# Predicting Transcriptional Responses to Diverse Perturbations with CellGemma

CellGemma is an autoregressive language model based on Gemma 4 E4B (4.5B effective parameters) that predicts transcriptional responses to small-molecule, genetic, cytokine, and clinical perturbations. Trained on roughly 564 million single-cell profiles (500 billion tokens) and fine-tuned on 10 perturbation datasets (15,905 perturbations, 235 cell lines, 20 tissue lineages), it uses residual perturbation modeling: given a baseline cell sentence and a perturbation description (SMILES or STRING interactome sequences), it generates signed residual differential-expression gene sequences relative to the population mean, using 19,881 dedicated gene tokens and a non-negative exponential-constrained expression reconstruction decoder. Across 32 held-out evaluation settings with 7 generalization mechanisms, it recovers 49% of the achievable biological signal on differential-expression (Pearson Δ) correlation versus 33% for a mean-shift baseline and 31% for the best published broad-coverage model TxPert; it is the only method covering all settings and beating the mean baseline in each (win rate 1.00 across 146 pairwise comparisons). Scaling experiments show perturbation and cellular-context diversity matters more than per-condition observation depth. In prospective validation, the model simulated genome-wide knockdowns (19,880 genes) and virtual screening of 15,000 compounds in thyroid cancer cell lines with low or no GPNMB expression (B-CPAP, IHH-4, TPC-1); wet-lab experiments confirmed NVP-BHG712 increased surface GPNMB in a concentration-dependent manner in all three lines and enhanced GPNMB CAR T cell killing (in B-CPAP and IHH-4), while marimastat and DMH-1 worked only in B-CPAP, and tesaglitazar and TGX-221 showed no visible effect.

## Practical use

It illustrates how residual modeling, gene-native tokenization, and knowledge-graph conditioning let a foundation model beat population-mean baselines; its scaling finding that data diversity beats data depth can inform perturbation-prediction dataset design; and the virtual-screening plus wet-lab validation workflow demonstrates a paradigm for generating testable cancer-biology hypotheses with models.

## Evidence and limitations

Benchmark signal-to-noise ceilings differ and baseline architectures cover 11 to 32 settings, so cross-method comparisons rely on shared subsets; training data concentrates on cancer cell lines and immune cells, so generalization to broader tissues and diseases is not well characterized. Prospective experiments used only established thyroid cancer cell lines, leaving selectivity in healthy tissue, activity in more complex tumor microenvironments, and dose safety windows undetermined; CAR T killing enhancement varied by cell line and compound (TPC-1 remained resistant despite elevated surface GPNMB), and the report itself describes the model as a research-stage tool for generating experimentally testable hypotheses rather than clinical advice.

[Source](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)
