# Pushing the frontiers of density functionals by solving the fractional electron problem

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/452b855a4390aaead0ef409b4edbcc25c18f575938e80ba70d19cca5ff57e72f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This technical report describes DM21, a density functional from DeepMind designed to fix charge delocalization and strong correlation errors that arise when traditional DFT approximations violate exact fractional-electron conditions. The model learns only the exchange-correlation term, using an MLP to predict an enhancement factor from local and non-local features of occupied Kohn-Sham orbitals (density, gradient, kinetic energy density, local HF exchange energy density) within a local range-separated hybrid functional, integrated into PySCF. Training data comprised 1161 main-group molecular reactions (labels from literature or CCSD(T)/CBS calculations), 1074 fractional-charge (FC) and fractional-spin (FS) constraint samples for H-Ar atoms, and an SCF gradient regularizer based on perturbation theory over 931 systems, enabling self-consistent use of the functional's derivative. DM21 correctly yields piecewise linearity under FC and constant energy under FS, improving cases such as charged molecule dissociation, closed-shell stretching, charge localization in DNA base pairs, spin symmetry in compressed hydrogen chains, and diradical transition states (e.g., bicyclobutane). On GMTKN55 it achieves a MoM error of 1.50 kcal/mol, better than the best hybrids (e.g., PW6B95:D30 at 1.98) and approaching pricier double hybrids; on MB16-43 the error is below 5 kcal/mol (ωB97X exceeds 30, SCAN about 15), on QM9 the MAE is 1.66 kcal/mol, and on the BBB bond dissociation benchmark 13.20 kcal/mol versus 52.90–70.28 for conventional hybrids. Ablations show FC and FS data together are necessary for the improvements in bond dissociation and barriers, and D3 dispersion correction contributes to performance.

## Practical use

Offers a reusable machine-learning framework for DFT functional development: how to express exact conditions like fractional charge/spin as training data, how to use an SCF loss for self-consistent convergence, and an evaluation pipeline with BBB, GMTKN55, and QM9 plus detailed error tables. The ablations (DM21m/mc/mu, no-D3 variants) help judge each constraint's marginal contribution; code and weights were released in the DeepMind research repository.

## Evidence and limitations

Training and evaluation focus on H-Kr main-group chemistry; the report explicitly advises against use on heavier atoms beyond Kr (62 heavy-atom reactions tested only via pseudopotential extrapolation). Neutral molecules can show energy 'bumps' at moderate bond lengths requiring fractional-occupation optimization; HOMO energies and ionization potentials remain biased so orbital energies need careful use; 178 GMTKN55 reactions overlap the training set; and some cases (e.g., the dehydro-Diels-Alder transition state) lack reliable high-accuracy references, so trust in DM21 there is inferred rather than directly validated.

[Source](https://storage.googleapis.com/deepmind-media/papers/Data_Driven_Density_Functional_Design/data_driven_density_functional_design_unformatted.pdf)
