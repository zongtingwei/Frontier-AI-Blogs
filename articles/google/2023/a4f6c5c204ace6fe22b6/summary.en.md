---
article_id: a4f6c5c204ace6fe22b6
source_content_hash: d990f166f83505c344e18ee0ecc2bb46dab790685247e6ac8223a3f64896547d
source_summary_hash: cb8ceef7f56f68e67206597ad96563aef1cfbdf9d41bf63f512cd1b5decfbd06
generated_at: '2026-11-16T15:50:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: scientifically interesting and classically intractable stopping power
  calculations can be quantum simulated with roughly the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: fb6d9f2516f99c3db3e64929359414a7c67236e3e2af3d8212e7dd3ccc618af3
---

# Quantum computation of stopping power for inertial fusion target design

This report presents a protocol for first-principles quantum computation of material stopping power (the rate at which moving charged particles lose kinetic energy in a material) on a fault-tolerant quantum computer, targeting warm dense matter (WDM) simulations for inertial confinement fusion (ICF) target design. The method uses a first-quantized plane-wave representation of electrons and projected particles, treating projected particles as quantum dynamical degrees of freedom to avoid time-dependent Hamiltonian simulation; the initial electronic state is a Slater-determinant thermal ensemble sampled from Mermin Kohn-Sham DFT, projected particles are Gaussian wave packets, and time evolution is implemented with qubitization/QSP and an eighth-order product formula, comparing Monte Carlo sampling with Kothari-O'Donnell Heisenberg scaling for kinetic energy estimation. Resource estimates for three ICF-relevant systems (alpha particle + hydrogen, proton + deuterium, proton + carbon) show a fully converged alpha-hydrogen calculation needs about 10^17 (QSP) or 10^15 (product formula) Toffoli gates and about 10^3 logical qubits, roughly 100x the Toffoli cost of quantum simulations of molecules like FeMoCo; a reduced benchmark-sized case (29 particles) drops to about 10^13 Toffoli gates.

## Practical use

It provides the first constant-factor-level resource baseline for assessing the cost of fault-tolerant quantum simulation of real-time electronic dynamics relevant to WDM/ICF, with a block-encoding extension method reusable for other hybrid non-Born-Oppenheimer first-quantized simulations; the reduced-scale scheme can serve as a quantum benchmark design reference for testing the accuracy of classical approximations such as TDDFT.

## Evidence and limitations

The report is purely a theoretical resource estimate and algorithm protocol, with no execution on quantum hardware and no new stopping power physics data; the sampling overhead analysis relies on simplifying assumptions (e.g., fixed wave packet variance, thermal ensemble sampling cost dominated by observable variance), leaving the full finite-temperature initial-state sampling cost to future work, and the authors note the estimates are likely high with loose product-formula bounds, so algorithmic improvements could substantially reduce the cost.

[Source](https://arxiv.org/pdf/2308.12352v1)
