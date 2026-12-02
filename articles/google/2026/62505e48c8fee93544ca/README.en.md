# Predicting Transcriptional Responses to Diverse Perturbations with CellGemma

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2bc6a2c2274f14bbab0afdad8dfdecb010e6844645d7f0885d92acf4bac69df8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-01

CellGemma is an autoregressive language model based on Gemma 4 E4B (4.5B effective parameters) that predicts transcriptional responses to small-molecule, gene (CRISPR), cytokine, and clinical tumor microenvironment perturbations. It takes baseline cell sequences (top 1,000 expressed genes) plus perturbation descriptions (SMILES or STRING interactome text) and generates signed residual differential expression relative to a population mean prior, using a vocabulary extended with 19,881 gene tokens and a decoder with non-negative exponential constraints and asymmetric loss. Trained on ~564M single-cell profiles (500B tokens) and fine-tuned on 10 perturbation datasets (15,905 perturbations, 235 cell lines, 20 tissue lineages), it recovers 48.9% of achievable signal (Pearson Δ) across 32 held-out settings under 7 generalization regimes, beating the mean-shift baseline (32.7%) and TxPert (30.8%); it is the only broad-coverage method beating the mean baseline in all 32 settings, with a 1.00 win rate against all published baselines (146 comparisons). Data scaling experiments show perturbation and cell-context diversity matters more than per-condition depth. Prospective validation on GPNMB-low/negative thyroid cancer cell lines (19,880 knockdowns and 15,000 compounds virtually screened) was followed by wet-lab testing: NVP-BHG712 induced dose-dependent surface GPNMB upregulation in three cell lines and enhanced GPNMB CAR T killing of B-CPAP and IHH-4, while marimastat and DMH-1 effects were selective for B-CPAP.

## Practical use

Offers a unified architecture and benchmark design for perturbation response prediction (7 generalization regimes, cross-dataset leakage protection, dual Normalized Recovery and Benchmark Score metrics), with residual modeling, gene-native tokenization, and STRING conditioning components and ablations to inform model building. The virtual screening-to-wet-lab pipeline shows a path for AI-prioritized CAR T antigen modulation hypothesis generation, and the scaling results suggest perturbation datasets should prioritize condition coverage over per-condition depth.

## Evidence and limitations

Predictions for unseen perturbations and contexts are limited by reliance on the population prior and training coverage, and the truncated residual representation underperforms on threshold-free whole-genome ranking metrics like ROC-AUC; training data concentrate on cancer cell lines and immune cells. Prospective experiments used only established cell lines with ~2 replicates per condition and CAR T from two healthy donors, leaving selectivity, effects on healthy tissue, therapeutic windows, and complex tumor/immune microenvironments untested; shared model assumptions across the two screens may produce correlated errors, and the work is a research-stage proof of concept, not clinical guidance.

[Source](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)
