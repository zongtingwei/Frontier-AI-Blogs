# A7D CASP13 Technical Report: De Novo Protein Structure Prediction with Deep-Learning-Based Scoring

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c67b8663c34adc8409b09a27e7e4026afa921ee4518393ca501495b44c943049.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This report describes DeepMind and UCL's A7D free-modelling system submitted to CASP13, comprising three variants that use MSAs and profiles from HHBlits and PSI-BLAST, no templates, and no server predictions, with minimal human intervention. Scoring relies on two deep residual convolutional neural networks: one trained on a non-redundant PDB subset to predict inter-residue C-beta distances and compute likelihood scores from MSA features, and another that directly outputs a combined score of structural geometry, MSA features, and contact predictions. Modeling follows two paths: fragment assembly of 9-residue backbones sampled from a DRAW model in memory-augmented simulated annealing (Variant 1 with Rosetta score2, Variant 2 without Rosetta), followed by Rosetta fast relax and domain assembly; and Variant 3, which skips domain splitting and optimizes the full chain by gradient descent on a combined distance-score, torsion-angle likelihood, and score2 objective. Five ranked predictions were submitted per target; from T0975 onward Variants 1 and 3 ran in parallel, candidates were biased toward Variants 2 or 3, and a few cases involved manual ranking.

## Practical use

Shows the concrete design of AlphaFold's predecessor at CASP13: dual-network scoring (residue distance prediction plus direct scoring), fragment-assembly simulated annealing, gradient-descent full-chain optimization, and domain-splitting and decoy-selection strategies for template-free modeling, directly illustrating how deep-learning scoring plugs into traditional structure prediction pipelines.

## Evidence and limitations

This is a CASP13-era method report describing the system as implemented then, not later versions. Results depend on MSA quality, chains in complexes were treated independently with no interface evaluation, some decoy selection and the T0999 domain splitting involved human intervention, and the report gives no systematic accuracy numbers or comparison to other groups.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-using-ai-for-scientific-discovery/A7D_AlphaFold.pdf)
