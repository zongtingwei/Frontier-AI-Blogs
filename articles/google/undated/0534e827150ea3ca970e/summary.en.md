---
article_id: 0534e827150ea3ca970e
source_content_hash: 29a0e2cc3198651129f51bebe12f9d80b1e3dfc64a2ab22f06f154525e9a84fe
source_summary_hash: 677fd30bbd89d23fbb4eb20a0090a527f86395d599c58666ae08a41722fdea6d
generated_at: '2026-11-16T15:52:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Trained on organism-wide human and mouse single-cell atlases and bulk
  functional genomics data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: e624470ba098c35d84499aa756d0b5ba7da096be6aac2da4b6d44242d81b674f
---

# AlphaGenome 2 predicts regulatory activity and variant effects across cell states

Google DeepMind's technical report introduces AlphaGenome 2 (AG2), a conditional sequence-to-function model that takes 1-Mb human or mouse DNA plus condition inputs (tissue, cell line, cell type, cell state) and species identifier to predict multimodal outputs including RNA coverage, CAGE, splicing, chromatin accessibility, histone marks, transcription factor binding, CpG methylation, contact maps, and gene expression. Conditions are injected via FiLM layers early in the network, with four-stage training (pretraining, conditional refinement, distillation, post-training) adding ~3,977 pseudobulk single-cell scRNA-seq/scATAC-seq tracks from 36 studies, cell-type-resolved methylation for 185 human conditions, and post-training on over 107 million human single-cell expression profiles. Benchmarks show GTEx tissue expression prediction median Pearson r=0.71 (vs 0.61 for AG1); GTEx eQTL causal recall at 90% precision improved from 17% to 26%; TenK10K single-cell sc-eQTL causal recall rose from 16% to 30% and sign prediction from 23% to 43%; enhancer-gene linking reached AUPRC 0.78 on ENCODE-rE2G (vs 0.73). Expression conditioning enables generalization to unseen datasets without fine-tuning, beating CREsted trained on the same Parkinson's disease brain cohort for caQTL sign prediction (AUC 0.892 vs 0.850). The report also releases an enhancer-gene linking map across 640 conditions and effect scores for ~7 million variants across 510 conditions.

## Practical use

Useful for genomics researchers seeking design details of conditional sequence models (FiLM conditioning, distillation, single-cell expression autoencoder post-training) and training corpus composition; the enhancer-gene map and GWAS variant effect scores can directly support in silico annotation of variants, target genes, and relevant cell types at complex trait loci. The benchmark designs (causal/sign/effect-size tasks, stratification by distance and peak presence) on GTEx, TenK10K, and IBDverse are reusable for evaluating similar models.

## Evidence and limitations

All results are self-reported computational predictions and benchmark evaluations with no new wet-lab validation; at 90% precision AG2 recalls only a minority of fine-mapped eQTLs, and may underestimate variant effects outside accessible chromatin, at extreme distances, or involving post-transcriptional mechanisms. Transient, stimulated, and disease states are undercovered, fine-grained states like neuronal subpopulations remain hard to distinguish, and the report explicitly notes it is unclear whether the model predicts regulatory responses to gene knockout, overexpression, or dynamic state shifts, and that the model and outputs are not validated for clinical or diagnostic use.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/alphagenome-2.pdf)
