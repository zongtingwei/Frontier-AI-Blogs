# AlphaGenome Atlas: in silico mutagenesis of the entire human genome improves prioritization and interpretation of non-coding variants

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/07011853872613cb7bd3ce8ca62cd2621ad50b0a16e6f5dec3e480b3d190af2c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

AlphaGenome Atlas applies the AlphaGenome model to all ~9 billion possible single-nucleotide variants in hg38 and over 100 million observed indels from gnomAD, UK Biobank, and All of Us, predicting 12 classes of molecular phenotypes (splicing, chromatin accessibility, transcription factor binding, histone marks, RNA-seq, etc.) with ~27,000 scalar predictions per variant on average. From precomputed scores the authors train an 18-feature AlphaGenome Variant Impact (AVI) score with SHAP feature attribution, and use TF-MoDISco/MotifCompendium/FiNeMo on contribution scores to identify 2,601 motifs and ~253 billion motif instances. AVI outperforms comparators on ClinVar intronic (AUPRC 0.76 vs GPN-Star-V 0.44), synonymous (0.57 vs CADD 0.35), and 3'UTR (0.50 vs 0.18) benchmarks, and ranks highest in 8 of 10 saturated genome-editing screens. Applications include helping resolve a case of epileptic encephalopathy (a DNM1 intronic splice variant, minigene experiment AUPRC 0.943) and boosting rare non-coding variant aggregated association discovery by 22% across 2,028 plasma proteins in UK Biobank.

## Practical use

Genetics researchers can query precomputed genome-wide variant scores, AVI scores, and feature attributions via API or web interface for non-coding variant prioritization, VUS interpretation, rare disease candidate variant screening, and filtering in rare variant aggregated association studies; the motif atlas supports studying cell-type-specific cis-regulatory elements and transcription factor functional classification.

## Evidence and limitations

The report states that Atlas and AVI are research tools predicting molecular effects only and cannot serve alone as clinical diagnostic evidence. AlphaGenome has training data gaps (no coverage of non-polyadenylated non-coding RNAs, uneven cell type distribution), does not model trans-regulatory mechanisms, the motif atlas is limited by model prediction fidelity with broad labels, and the UK Biobank analysis used a slightly earlier internal Atlas version due to a temporary RAP platform outage.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome/alphagenome-atlas.pdf)
