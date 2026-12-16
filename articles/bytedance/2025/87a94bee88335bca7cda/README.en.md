# A Unified Predictive and Generative Solution for Liquid Electrolyte Formulation

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/d3ddc0d3c66aba81ed02c8ede47a7cd1e10a95ceaab485188997dc7982ca3c9a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-09

A ByteDance technical report presents a unified framework combining forward prediction and inverse generation for liquid electrolyte formulation. The predictor uses a three-stage pipeline: a GNN (modified EGT architecture) pretrained on over 240,000 single-molecule records spanning 11 properties (melting point, viscosity, etc.); a permutation-invariant electrolyte-level aggregation model pretrained on 104,657 formulations from OPLS force-field all-atom MD simulations; and fine-tuning on 10,407 experimental conductivity measurements covering 62 solvents and 17 lithium salts, with empirical equations embedding physical constraints on temperature and salt-concentration dependence (including a Walden-rule viscosity prior). Fine-tuned performance reaches R²=0.985 for conductivity and R²=0.953 for anion ratio. The generator is a conditional DDPM diffusion model trained on synthetic data from the predictor, producing electrolyte embeddings conditioned on target conductivity and anion ratio, decoded back into molecules and molar ratios (BoM vectors), with classifier-guided diffusion (CGD) enforcing base-formulation constraints—success rates improved roughly 30-fold under an EC>20% constraint and by at least three orders of magnitude with EC/DMC/EMC each above 20%. In experimental validation, 10 of 11 generated formulations hit the target conductivity range, and three ~15 mS/cm formulations showed Raman FSI⁻ peak shifts indicating anion-concentrated solvation structures (e.g., MA/DEC/EA/EMC/LiFSI).

## Practical use

Offers a complete workflow for property prediction and generation in molecular mixtures: how physical priors (permutation invariance, empirical temperature-concentration equations) are built into architectures, how MD simulation data extends chemical-space coverage during pretraining, and how diffusion models handle multi-objective, multi-constrained formulation design. Data and model weights are on HuggingFace and code on GitHub, enabling reproduction or transfer to other multi-component chemical systems.

## Evidence and limitations

Anion ratio is only an indirect proxy for interfacial stability; only several hundred Coulombic-efficiency records exist and no direct battery cycling tests were performed; Raman peak shifts are qualitative evidence of solvation structure without quantified anion coordination. The generator operates in a fixed chemical space (62 solvents, LiPF6 and LiFSI) with training data limited to 10 mol% salt concentration and 25°C, and accuracy and diversity degrade for out-of-distribution targets like 30 mS/cm; the model ignores chemical stability, reactivity, and solubility—the DOL/LiFSI system and 10 generated formulations were judged unreliable due to polymerization or crystallization; the MD conductivity methods (NE and Mistry) carry simplifying assumptions; experimental validation was done by an external company (HEFEI FANGTIYA LLC) at small scale (18 formulations); ByteDance Inc. holds related intellectual property.

[Source](https://arxiv.org/pdf/2504.18728)
