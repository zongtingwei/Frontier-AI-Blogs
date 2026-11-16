---
article_id: 0a83405dcbd0313f2567
source_content_hash: 19866e6fac6db632fece693496fed8b179d51af2daf4f1776a46c8b2710383f2
source_summary_hash: 2e889b229d0d12deb384e27a278b1362a32ad1d7fcca8160af759bf534899f60
generated_at: '2026-11-16T15:52:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'AlphaGenome Atlas: in silico mutagenesis of'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 7fd52a3c19562108da6e146b073b8e99998604aabeebb3ffbce392b338fbab82
---

# AlphaGenome Atlas: in silico mutagenesis of the entire human genome improves prioritization and interpretation of non-coding variants

AlphaGenome Atlas applies the AlphaGenome model to all ~9 billion possible single-nucleotide variants in hg38 and over 100 million observed indels from gnomAD, UK Biobank, and All of Us, predicting 12 classes of molecular phenotypes (splicing, chromatin accessibility, transcription factor binding, histone marks, RNA-seq, etc.) with ~27,000 scalar predictions per variant on average. From precomputed scores the authors train an 18-feature AlphaGenome Variant Impact (AVI) score with SHAP feature attribution, and use TF-MoDISco/MotifCompendium/FiNeMo on contribution scores to identify 2,601 motifs and ~253 billion motif instances. AVI outperforms comparators on ClinVar intronic (AUPRC 0.76 vs GPN-Star-V 0.44), synonymous (0.57 vs CADD 0.35), and 3'UTR (0.50 vs 0.18) benchmarks, and ranks highest in 8 of 10 saturated genome-editing screens. Applications include helping resolve a case of epileptic encephalopathy (a DNM1 intronic splice variant, minigene experiment AUPRC 0.943) and boosting rare non-coding variant aggregated association discovery by 22% across 2,028 plasma proteins in UK Biobank.

## Practical use

Genetics researchers can query precomputed genome-wide variant scores, AVI scores, and feature attributions via API or web interface for non-coding variant prioritization, VUS interpretation, rare disease candidate variant screening, and filtering in rare variant aggregated association studies; the motif atlas supports studying cell-type-specific cis-regulatory elements and transcription factor functional classification.

## Evidence and limitations

The report states that Atlas and AVI are research tools predicting molecular effects only and cannot serve alone as clinical diagnostic evidence. AlphaGenome has training data gaps (no coverage of non-polyadenylated non-coding RNAs, uneven cell type distribution), does not model trans-regulatory mechanisms, the motif atlas is limited by model prediction fidelity with broad labels, and the UK Biobank analysis used a slightly earlier internal Atlas version due to a temporary RAP platform outage.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome/alphagenome-atlas.pdf)
