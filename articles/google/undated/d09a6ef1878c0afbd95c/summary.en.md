---
article_id: d09a6ef1878c0afbd95c
source_content_hash: 781d27699911eb319a6e0c899ccd38697335c7c0b45b696c823f2590e4865846
source_summary_hash: bbe8d6a08f95336a6781f773de308a329df910aaad0e67162cee35309c6c30f8
generated_at: '2026-11-16T15:51:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A7D CASP13 submissions were produced by three variants of an automatic
  free­modelling structure
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:42+00:00'
  input_hash: 5a269fe127981d2ad6e56d12c855b9cc039752a7a82a29599de35ab68fab8303
---

# A7D CASP13 Technical Report: De Novo Protein Structure Prediction with Deep-Learning-Based Scoring

This report describes DeepMind and UCL's A7D free-modelling system submitted to CASP13, comprising three variants that use MSAs and profiles from HHBlits and PSI-BLAST, no templates, and no server predictions, with minimal human intervention. Scoring relies on two deep residual convolutional neural networks: one trained on a non-redundant PDB subset to predict inter-residue C-beta distances and compute likelihood scores from MSA features, and another that directly outputs a combined score of structural geometry, MSA features, and contact predictions. Modeling follows two paths: fragment assembly of 9-residue backbones sampled from a DRAW model in memory-augmented simulated annealing (Variant 1 with Rosetta score2, Variant 2 without Rosetta), followed by Rosetta fast relax and domain assembly; and Variant 3, which skips domain splitting and optimizes the full chain by gradient descent on a combined distance-score, torsion-angle likelihood, and score2 objective. Five ranked predictions were submitted per target; from T0975 onward Variants 1 and 3 ran in parallel, candidates were biased toward Variants 2 or 3, and a few cases involved manual ranking.

## Practical use

Shows the concrete design of AlphaFold's predecessor at CASP13: dual-network scoring (residue distance prediction plus direct scoring), fragment-assembly simulated annealing, gradient-descent full-chain optimization, and domain-splitting and decoy-selection strategies for template-free modeling, directly illustrating how deep-learning scoring plugs into traditional structure prediction pipelines.

## Evidence and limitations

This is a CASP13-era method report describing the system as implemented then, not later versions. Results depend on MSA quality, chains in complexes were treated independently with no interface evaluation, some decoy selection and the T0999 domain splitting involved human intervention, and the report gives no systematic accuracy numbers or comparison to other groups.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-using-ai-for-scientific-discovery/A7D_AlphaFold.pdf)
