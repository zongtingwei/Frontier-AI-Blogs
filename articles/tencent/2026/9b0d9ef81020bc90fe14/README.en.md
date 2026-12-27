# HyDeNovo-1.0 Technical Report

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/64872cc6773254257441bb33fd08467c1e6bdd071bca3cbd22f93c16907b5e79.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-22

HyDeNovo-1.0 is a general biomolecular design model that jointly generates protein sequences and all-atom structures, built from a Bio-VA-VAE molecular tokenizer (32-dim per-residue vectors) and a 213.8M-parameter flow generator, totaling 471.0M parameters. It supports direct generation from chain length, motif scaffolding around catalytic sites, and design of interfaces with proteins, small molecules, and DNA. On the RFD4-Proteina benchmark (200 attempts per condition, 33,600 designs total), AlphaFold 3 evaluation passed at least one design in 167 of 168 conditions, and protein interface design improved over RFD4-Proteina High (backbone input 32.0% vs 19.3%; all-atom input 29.2% vs 16.9%). Multimodal preference training (MPT) raised DISCO ligand pass rates by 4.1 percentage points but lowered M-CSA catalytic motif pass rates by 2.1 points and reduced the share of all-alpha monomer folds. The report also tests generalization to recent (post-February 2025) targets, functional prompt guidance, and binding site prediction, noting that binding, selectivity, and catalytic activity require experimental validation.

## Practical use

Readers can learn the model's architecture (residue-residue pair bidirectional updates, Flow-DPO preference training), benchmark evaluation protocols, and ablation findings, useful for comparing pass rates, cluster diversity, and compute costs of protein/ligand interface design methods; benchmark data and analysis code are provided for verification.

## Evidence and limitations

All results are computational (AF3, Boltz-2 and other predictors), with no wet-lab validation of binding, selectivity, or catalytic activity; some evaluation predictors contributed to preference-training labels, limiting independence. DNA has only three targets, too few to reliably rank methods, and long-chain evaluation relies on Boltz-2 with small sample sizes.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hyra-results/main/AI4Science/hydenovo/HyDeNovo_Technical_Report.pdf)
