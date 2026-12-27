---
article_id: 9b0d9ef81020bc90fe14
source_content_hash: 8ef1e1826a5b9ae88b0cda054e438ec3ce77ae8990a89df27d67f65411db34a7
source_summary_hash: 4f7e8aaa950e5a9eacc86f46309c63e0f7516940ffefbf24c3cc88ae55453fd9
generated_at: '2026-12-27T00:50:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On the RFD4-Proteina benchmark, we evaluated 33,600 designs at 200
  attempts per target condition
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-27T00:50:52+00:00'
  input_hash: 63087f8a9741458dfb26aaeab4868c7062a7c84f86e79a8b97734f31067b9509
---

# HyDeNovo-1.0 Technical Report

HyDeNovo-1.0 is a general biomolecular design model that jointly generates protein sequences and all-atom structures, built from a Bio-VA-VAE molecular tokenizer (32-dim per-residue vectors) and a 213.8M-parameter flow generator, totaling 471.0M parameters. It supports direct generation from chain length, motif scaffolding around catalytic sites, and design of interfaces with proteins, small molecules, and DNA. On the RFD4-Proteina benchmark (200 attempts per condition, 33,600 designs total), AlphaFold 3 evaluation passed at least one design in 167 of 168 conditions, and protein interface design improved over RFD4-Proteina High (backbone input 32.0% vs 19.3%; all-atom input 29.2% vs 16.9%). Multimodal preference training (MPT) raised DISCO ligand pass rates by 4.1 percentage points but lowered M-CSA catalytic motif pass rates by 2.1 points and reduced the share of all-alpha monomer folds. The report also tests generalization to recent (post-February 2025) targets, functional prompt guidance, and binding site prediction, noting that binding, selectivity, and catalytic activity require experimental validation.

## Practical use

Readers can learn the model's architecture (residue-residue pair bidirectional updates, Flow-DPO preference training), benchmark evaluation protocols, and ablation findings, useful for comparing pass rates, cluster diversity, and compute costs of protein/ligand interface design methods; benchmark data and analysis code are provided for verification.

## Evidence and limitations

All results are computational (AF3, Boltz-2 and other predictors), with no wet-lab validation of binding, selectivity, or catalytic activity; some evaluation predictors contributed to preference-training labels, limiting independence. DNA has only three targets, too few to reliably rank methods, and long-chain evaluation relies on Boltz-2 with small sample sizes.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hyra-results/main/AI4Science/hydenovo/HyDeNovo_Technical_Report.pdf)
