---
article_id: d4da0693e047d5a93716
source_content_hash: 59265a537cd0fbf7ca72838506d69b3ce49b130e66636ca58a832e83c1641ea4
source_summary_hash: 4a5b72a3e522e9b6f3bf2dd8741b638f24980491be7a9f3e6d7401aa22881423
generated_at: '2026-11-16T11:12:01+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: We achieved a high degree of accuracy when predicting the physical
  properties of a protein structure
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:01+00:00'
  input_hash: bc9c017c10b88bc5ef6349e1635b7b4b379d300c0ed3c99f218298e71b569596
---

# AlphaFold: Using AI to Predict Three-Dimensional Protein Structures

The blog describes the CASP13 version of AlphaFold, which predicts distributions of distances between amino-acid residue pairs and angles between connecting chemical bonds from a genetic sequence, then combines the probabilities into structure scores. It searches for complete structures in two ways: repeatedly replacing structural pieces with fragments proposed by a generative network, or optimising scores by gradient descent over entire protein chains. The official report places the system first among CASP13 entrants and quotes the CASP organisers as calling the advance in computational prediction unprecedented; the corresponding code was released.

## Practical use

It clarifies the technical path from sequence to distances, angles, and three-dimensional structures, and points to the code released at the time for studying or replicating the CASP13 results.

## Evidence and limitations

These are computational predictions and officially reported CASP13 results, not wet-lab or clinical validation. Disease research, drug discovery, protein design, and pollutant degradation are presented as potential uses, and the blog states that quantifiable impact requires further work.

[Source](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery-2020)
