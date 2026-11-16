---
article_id: e9c4fb8224c9c7a97663
source_content_hash: 947ac10637d3ca0b674c4357150558e5f97258b890ed62f7a6cb2ffa7d351a9c
source_summary_hash: d68a086dea7189a8566cbb0367bd102b171ddddd6890497f4855f798defa4c31
generated_at: '2026-11-16T15:51:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: takes as input 1 megabase of DNA sequence and predicts thousands of
  functional
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 982cb2254a0c9a9e3d056c064b7711e71dea633149884b089de2b91bb1c06b2b
---

# AlphaGenome: advancing regulatory variant effect prediction with a unified DNA sequence model

This Google DeepMind technical report introduces AlphaGenome, which takes 1 Mb of human or mouse DNA sequence as input and predicts thousands of genomic tracks across 11 modalities (gene expression RNA-seq/CAGE/PRO-cap, splice site and site usage, splice junctions, chromatin accessibility DNase/ATAC, histone marks, transcription factor binding, and chromatin contact maps) at up to single-base-pair resolution—5,930 tracks for human and 1,128 for mouse. The architecture is a U-Net-style encoder-Transformer-decoder with roughly 450 million parameters, trained on 1 Mb inputs via sequence parallelism on 8 TPUv3 cores, using two stages: pretraining based on Borzoi cross-validation folds, then distillation from 64 all-folds teacher models into a single student model for variant effect prediction (inference under 1 second on one H100). In benchmarks, it matches or exceeds the strongest external models on 22 of 24 genomic track prediction tasks and 24 of 26 variant effect prediction tasks—for example, eQTL sign prediction auROC improves from 0.75 to 0.80 relative to Borzoi, cell-type-specific gene expression LFC gains +17.4%, and splice junction scoring beats Pangolin and DeltaSplice on most sQTL, GTEx splice anomaly, and ClinVar benchmarks. Ablations confirm the contributions of 1 bp target resolution, 1 Mb training sequence length, distillation, and multimodal learning, and a TAL1 oncogene variant example demonstrates cross-modal recapitulation of variant mechanisms.

## Practical use

Useful for computational biology and genetics researchers studying unified sequence-to-function model design (long context + base-pair resolution + multimodal distillation), and as a benchmark reference for noncoding variant annotation, sQTL/eQTL/caQTL variant scoring, splice anomaly analysis, and enhancer-gene association studies. The report includes practical details such as 19 recommended variant scoring configurations, quantile calibration, and ISM contribution scores for reproducing or extending variant effect workflows.

## Evidence and limitations

The self-reported evaluations are mainly on human data, with species coverage limited to human and mouse; effects of distal regulatory elements beyond 100 kb remain poorly captured, tissue-specific and condition-specific variant effects are still challenging, and no personal genome prediction benchmarks were run. The model predicts molecular consequences and cannot directly predict phenotypes or disease outcomes; it did not beat Pangolin on the MFASS splice benchmark (auPRC 0.51 vs 0.54), and conservation-integrating methods like CADD remain stronger for complex trait GWAS variant prioritization. All performance figures are self-reported benchmark results, not clinical validation.

[Source](https://storage.googleapis.com/deepmind-media/papers/alphagenome.pdf)
