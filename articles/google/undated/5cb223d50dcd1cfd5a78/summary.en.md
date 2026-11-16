---
article_id: 5cb223d50dcd1cfd5a78
source_content_hash: 6fcd9734fb368c2887af852c0214c6e95546dd6bb5779ea404fc280a7fd6379a
source_summary_hash: 55e4f4ecf10e8f055a6a162c8850ee6c00a7d9e49f5d4b0d04a6716e581afc11
generated_at: '2026-11-16T15:51:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "training a neural network on molecular data and\n   on fictitious\
  \ systems with fractional charge and spin. The resulting functional,\n\n   DM21"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 00184dd97b898925f8c1f2b268033378f90d7a208208e8f6f360cbc303f13bcb
---

# Pushing the frontiers of density functionals by solving the fractional electron problem

This technical report describes DM21, a density functional from DeepMind designed to fix charge delocalization and strong correlation errors that arise when traditional DFT approximations violate exact fractional-electron conditions. The model learns only the exchange-correlation term, using an MLP to predict an enhancement factor from local and non-local features of occupied Kohn-Sham orbitals (density, gradient, kinetic energy density, local HF exchange energy density) within a local range-separated hybrid functional, integrated into PySCF. Training data comprised 1161 main-group molecular reactions (labels from literature or CCSD(T)/CBS calculations), 1074 fractional-charge (FC) and fractional-spin (FS) constraint samples for H-Ar atoms, and an SCF gradient regularizer based on perturbation theory over 931 systems, enabling self-consistent use of the functional's derivative. DM21 correctly yields piecewise linearity under FC and constant energy under FS, improving cases such as charged molecule dissociation, closed-shell stretching, charge localization in DNA base pairs, spin symmetry in compressed hydrogen chains, and diradical transition states (e.g., bicyclobutane). On GMTKN55 it achieves a MoM error of 1.50 kcal/mol, better than the best hybrids (e.g., PW6B95:D30 at 1.98) and approaching pricier double hybrids; on MB16-43 the error is below 5 kcal/mol (ωB97X exceeds 30, SCAN about 15), on QM9 the MAE is 1.66 kcal/mol, and on the BBB bond dissociation benchmark 13.20 kcal/mol versus 52.90–70.28 for conventional hybrids. Ablations show FC and FS data together are necessary for the improvements in bond dissociation and barriers, and D3 dispersion correction contributes to performance.

## Practical use

Offers a reusable machine-learning framework for DFT functional development: how to express exact conditions like fractional charge/spin as training data, how to use an SCF loss for self-consistent convergence, and an evaluation pipeline with BBB, GMTKN55, and QM9 plus detailed error tables. The ablations (DM21m/mc/mu, no-D3 variants) help judge each constraint's marginal contribution; code and weights were released in the DeepMind research repository.

## Evidence and limitations

Training and evaluation focus on H-Kr main-group chemistry; the report explicitly advises against use on heavier atoms beyond Kr (62 heavy-atom reactions tested only via pseudopotential extrapolation). Neutral molecules can show energy 'bumps' at moderate bond lengths requiring fractional-occupation optimization; HOMO energies and ionization potentials remain biased so orbital energies need careful use; 178 GMTKN55 reactions overlap the training set; and some cases (e.g., the dehydro-Diels-Alder transition state) lack reliable high-accuracy references, so trust in DM21 there is inferred rather than directly validated.

[Source](https://storage.googleapis.com/deepmind-media/papers/Data_Driven_Density_Functional_Design/data_driven_density_functional_design_unformatted.pdf)
