# Quantum computation of stopping power for inertial fusion target design

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/93ef6148f93419e985f95fe3d5da667431fc23b0433cbde23b4e305b56e85db1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-08-23

This report presents a protocol for first-principles quantum computation of material stopping power (the rate at which moving charged particles lose kinetic energy in a material) on a fault-tolerant quantum computer, targeting warm dense matter (WDM) simulations for inertial confinement fusion (ICF) target design. The method uses a first-quantized plane-wave representation of electrons and projected particles, treating projected particles as quantum dynamical degrees of freedom to avoid time-dependent Hamiltonian simulation; the initial electronic state is a Slater-determinant thermal ensemble sampled from Mermin Kohn-Sham DFT, projected particles are Gaussian wave packets, and time evolution is implemented with qubitization/QSP and an eighth-order product formula, comparing Monte Carlo sampling with Kothari-O'Donnell Heisenberg scaling for kinetic energy estimation. Resource estimates for three ICF-relevant systems (alpha particle + hydrogen, proton + deuterium, proton + carbon) show a fully converged alpha-hydrogen calculation needs about 10^17 (QSP) or 10^15 (product formula) Toffoli gates and about 10^3 logical qubits, roughly 100x the Toffoli cost of quantum simulations of molecules like FeMoCo; a reduced benchmark-sized case (29 particles) drops to about 10^13 Toffoli gates.

## Practical use

It provides the first constant-factor-level resource baseline for assessing the cost of fault-tolerant quantum simulation of real-time electronic dynamics relevant to WDM/ICF, with a block-encoding extension method reusable for other hybrid non-Born-Oppenheimer first-quantized simulations; the reduced-scale scheme can serve as a quantum benchmark design reference for testing the accuracy of classical approximations such as TDDFT.

## Evidence and limitations

The report is purely a theoretical resource estimate and algorithm protocol, with no execution on quantum hardware and no new stopping power physics data; the sampling overhead analysis relies on simplifying assumptions (e.g., fixed wave packet variance, thermal ensemble sampling cost dominated by observable variance), leaving the full finite-temperature initial-state sampling cost to future work, and the authors note the estimates are likely high with loose product-formula bounds, so algorithmic improvements could substantially reduce the cost.

[Source](https://arxiv.org/pdf/2308.12352v1)
