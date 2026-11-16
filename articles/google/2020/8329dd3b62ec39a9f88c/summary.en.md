---
article_id: 8329dd3b62ec39a9f88c
source_content_hash: 775226338422903f599af49dcd0553e7831c41580ef8cb7202e623bfadccc99f
source_summary_hash: ec152f4e723a5d473b8a4c7c0229780fc0f039aec837279ef61b45df74ca6eb2
generated_at: '2026-11-16T11:06:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our latest AlphaFold system achieves a median score of 92.4 GDT overall
  across all targets
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:28+00:00'
  input_hash: 7ab2ee9bd2942607cb94ba6c5b9e9da0b73188cd56254fbce88951d2aa71db64
---

# AlphaFold2: A Solution to the 50-year-old Protein Folding Problem at CASP14

The blog announces that the latest AlphaFold system was recognized by CASP14 organizers as a solution to the 50-year-old protein folding grand challenge. In the CASP14 blind assessment, AlphaFold achieved a median 92.4 GDT across all targets, with average error around 1.6 Angstroms, and a median 87.0 GDT in the hardest free-modelling category. The system uses an attention-based neural network that iteratively reasons over a spatial graph of residues using multiple sequence alignments and residue-pair representations, trained on ~170,000 PDB structures with roughly 16 TPUv3s over a few weeks.

## Practical use

Explains AlphaFold2's method framework, CASP14 results and confidence measures, helping readers understand how computational structure prediction complements experimental determination, especially for hard-to-crystallize proteins like membrane proteins.

## Evidence and limitations

Accuracy is based on the CASP14 blind assessment and not every predicted structure is perfect; no peer-reviewed paper was published at the time, and problems like protein complexes and interactions with DNA/RNA remained unsolved; the SARS-CoV-2 predictions (ORF3a, ORF8) had only just been experimentally confirmed.

[Source](https://deepmind.google/blog/alphafold-a-solution-to-a-50-year-old-grand-challenge-in-biology)
