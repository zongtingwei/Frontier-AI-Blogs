---
article_id: 1ab84afba1f42cc6d4d5
source_content_hash: c74c4a5751031ca55d2df49efdcbbf226de44b9c3d2f63fa9a3b689d256ab3df
source_summary_hash: 23c3e55ee54a650c74c9a852ae8f8ef17a01c9a8d80bac50c8dd4d2067dca9aa
generated_at: '2026-11-16T11:12:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Both of these methods relied on deep neural networks that are trained
  to predict properties
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:10+00:00'
  input_hash: b4dc2b128ea5bbba661180ad53cdb3d8c41f296d68f6a445b7391ff09104c0be
---

# AlphaFold: Computational Prediction of Three-Dimensional Protein Structures

The blog introduces the early AlphaFold system for predicting three-dimensional protein structure from genetic sequence alone, ranking first among CASP13 entrants and focusing on de novo modeling without previously solved protein templates. Both methods used neural networks to predict distances between amino-acid residues and angles between connecting chemical bonds, converting these predictions into structure scores: one generated and repeatedly substituted new fragments, while the other applied gradient descent directly to entire protein chains. The article connects structure prediction to disease research, drug discovery, and protein design, but presents these applications as future potential.

## Practical use

It explains the technical path from sequence to distance and angle distributions, structure scoring, and conformational search, contrasting fragment generation with whole-chain gradient-descent optimization; the CASP ranking supplies a computational-prediction competition reference from that period.

## Evidence and limitations

This was an official report of early CASP13 results, with the paper unpublished at the time. Although the page adds a note about structure predictions released in July 2022, the article's evidence remains computational competition performance, not wet-lab validation, drug efficacy, or clinical outcomes. Disease treatment, environmental applications, and reduced experimental costs were not quantitatively demonstrated.

[Source](https://deepmind.google/blog/alphafold-using-ai-for-scientific-discovery)
