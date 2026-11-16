---
article_id: 4dbdf30419cc7fa0e338
source_content_hash: 9ef48cb3a4ae0bdc6ce20ff83d22f25ccbf7cb0368dcc3ed5d21581b6bc32f06
source_summary_hash: 168bf2eeb9db7e366204bfa19d5522ba95b6c66a1f141ddeb5735ce131c6f113
generated_at: '2026-11-16T11:11:50+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: 'AlphaFold models are ultimately predictions: while often highly accurate
  they will sometimes be in error.'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:50+00:00'
  input_hash: b863e20f312fff4d8c46307ab539bbc8f6dafc72e2700e27be8356ca3dffc6ed
---

# AlphaFold for Accurate Protein Structure Prediction and Proteome-Scale Databases

The blog describes AlphaFold's two-stage network: it learns pairwise residue representations from a sequence and MSA, then predicts residue rotations and translations to produce atomic coordinates. In CASP14 blind assessment, most targets were predicted with high accuracy, with average RMSD-Cα below 1Å over the best-predicted 95% of residues; pLDDT and PAE estimate local confidence and relative domain positions. At the time, DeepMind released a JAX implementation and shared full-chain predictions with EMBL-EBI through AlphaFold DB.

## Practical use

Users can filter and interpret predictions using pLDDT and PAE, particularly for domain packing. Open-source inference and species-level bulk downloads then supported structural studies across large sequence databases.

## Evidence and limitations

Coordinates remain predictions rather than experimental structures. pLDDT below 50 should only indicate possible disorder; inter-domain accuracy was evaluated less extensively than intra-domain accuracy. Complexes, non-protein components, dynamics, and point-mutation responses remained open problems, and the V100 timing excludes MSA assembly.

[Source](https://deepmind.google/blog/enabling-high-accuracy-protein-structure-prediction-at-the-proteome-scale)
