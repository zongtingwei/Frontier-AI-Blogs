---
article_id: 825546b9e9e150a70467
source_content_hash: 2dcbb826666819e6be118781ae8608f327c2ec692d0a26aeabaecab6df017452
source_summary_hash: bbaadffe8974eb93d52a00e0c9ae1c014acd49b5a3e1f6582c263c8b8d5ece79
generated_at: '2026-11-16T07:28:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By grouping rare variants based on their predicted molecular effects,
  Hawkes uncovered 22% more
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:35+00:00'
  input_hash: 96f1b2d32e4f8f1679c5bd2670be4a6cb9be5de9e89380c6469b49d12d5c3bb7
---

# AlphaGenome Atlas: A predictive map of every possible DNA letter change in the human genome

AlphaGenome Atlas precomputes the molecular effects of 9 billion single-base variants across the human genome, combining AlphaGenome and AlphaMissense predictions into an AVI score to prioritize and interpret both coding and non-coding variants. According to the blog, a collaborator found that a DNM1 variant creates an aberrant splice site leading to protein elongation, with the prediction validated by experimental screening. In data from over 54,000 UK Biobank participants, grouping rare variants by predicted molecular effect uncovered 22% more non-coding genetic associations.

## Practical use

Useful for filtering candidate rare-disease variants, generating splice or gene-expression mechanism hypotheses via AVI feature attribution, and designing follow-up validation experiments with sequence motif resources; also serves as a reference for burden-style grouping analyses of non-coding rare variants.

## Evidence and limitations

The atlas is largely model predictions; validation of some variants does not validate the whole map, and population genetic associations are not causal or clinical proof. The blog gives no detailed numbers for its claimed benchmark-leading performance, and the model is explicitly not validated or approved for clinical use, not a substitute for medical advice, diagnosis, or treatment.

[Source](https://deepmind.google/blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome)
