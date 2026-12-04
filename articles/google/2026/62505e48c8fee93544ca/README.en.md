# Predicting Transcriptional Responses to Diverse Perturbations with CellGemma

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2f2e085527f7a0a925aa0cc0222b9aecd1cfa3628cf0afda2b332fe3b2c801ff.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-01

CellGemma is an autoregressive language model based on Gemma 4 E4B (4.5B effective parameters) that predicts transcriptional responses to small-molecule, genetic, cytokine, and clinical perturbations. Trained on roughly 564 million single-cell profiles (500 billion tokens) and fine-tuned on 10 perturbation datasets (15,905 perturbations, 235 cell lines, 20 tissue lineages), it uses residual perturbation modeling: given a baseline cell sentence and a perturbation description (SMILES or STRING interactome sequences), it generates signed residual differential-expression gene sequences relative to the population mean, using 19,881 dedicated gene tokens and a non-negative exponential-constrained expression reconstruction decoder. Across 32 held-out evaluation settings with 7 generalization mechanisms, it recovers 49% of the achievable biological signal on differential-expression (Pearson Δ) correlation versus 33% for a mean-shift baseline and 31% for the best published broad-coverage model TxPert; it is the only method covering all settings and beating the mean baseline in each (win rate 1.00 across 146 pairwise comparisons). Scaling experiments show perturbation and cellular-context diversity matters more than per-condition observation depth. In prospective validation, the model simulated genome-wide knockdowns (19,880 genes) and virtual screening of 15,000 compounds in thyroid cancer cell lines with low or no GPNMB expression (B-CPAP, IHH-4, TPC-1); wet-lab experiments confirmed NVP-BHG712 increased surface GPNMB in a concentration-dependent manner in all three lines and enhanced GPNMB CAR T cell killing (in B-CPAP and IHH-4), while marimastat and DMH-1 worked only in B-CPAP, and tesaglitazar and TGX-221 showed no visible effect.

## Practical use

It illustrates how residual modeling, gene-native tokenization, and knowledge-graph conditioning let a foundation model beat population-mean baselines; its scaling finding that data diversity beats data depth can inform perturbation-prediction dataset design; and the virtual-screening plus wet-lab validation workflow demonstrates a paradigm for generating testable cancer-biology hypotheses with models.

## Evidence and limitations

Benchmark signal-to-noise ceilings differ and baseline architectures cover 11 to 32 settings, so cross-method comparisons rely on shared subsets; training data concentrates on cancer cell lines and immune cells, so generalization to broader tissues and diseases is not well characterized. Prospective experiments used only established thyroid cancer cell lines, leaving selectivity in healthy tissue, activity in more complex tumor microenvironments, and dose safety windows undetermined; CAR T killing enhancement varied by cell line and compound (TPC-1 remained resistant despite elevated surface GPNMB), and the report itself describes the model as a research-stage tool for generating experimentally testable hypotheses rather than clinical advice.

[Source](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)
