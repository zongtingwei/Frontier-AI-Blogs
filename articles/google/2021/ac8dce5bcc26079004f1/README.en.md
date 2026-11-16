# Unbiasing Fermionic Quantum Monte Carlo with a Quantum Computer

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/545e43aac6b013aecb94e628c912b144729003b2259c23cce059bf3968471cf7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-07-05

This report presents QC-AFQMC, a quantum-classical hybrid algorithm in which imaginary-time evolution runs on a classical computer while the quantum processor uses shadow tomography to estimate overlaps between a quantum trial wavefunction and random walker samples (Slater determinants), constraining the fermion sign problem and removing bias from classical constraints. Experiments ran on Google's 54-qubit Sycamore processor at scales up to 16 qubits: an 8-qubit H4 model (STO-3G and cc-pVQZ bases, 120 orbitals) reached chemical accuracy (~1 kcal/mol) for atomization energies and showed resilience to circuit noise (~0.5% CZ gate error); a 12-qubit N2 model (cc-pVTZ, 60 orbitals) gave bond-stretching errors of -2 to 1 kcal/mol, outperforming CCSD(T) (up to 14 kcal/mol deviation) and classical AFQMC; a 16-qubit diamond model also improved on classical AFQMC. The algorithm supports active spaces on few qubits with classically supplemented virtual correlation energy at no extra measurement cost.

## Practical use

Readers learn how to embed a quantum processor into AFQMC as a constraint solver, see a concrete experimental implementation of shadow tomography for overlap estimation, and gain engineering details on active spaces with virtual correlation energy and noise resilience—useful for quantum chemistry simulation algorithm designers and researchers evaluating NISQ-era ground-state computation routes.

## Evidence and limitations

Results rest on Google's reported Sycamore experiments and small systems (at most 16 qubits, 120 orbitals), without achieving practical quantum advantage over classical methods; shadow tomography's classical post-processing has exponential cost, and exponentially decaying overlap values create measurement cost problems as systems grow. The CCSD(T) and AFQMC comparisons hold only for the reported benchmark systems and basis sets, and the quantum advantage discussion (Appendix F) is a forward-looking analysis, not an experimental conclusion.

[Source](https://arxiv.org/pdf/2106.16235)
