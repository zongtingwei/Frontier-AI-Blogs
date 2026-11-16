# Discovery of Unstable Singularities

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ade2c449cbbc9314504fcf715f91f33d706960c93dea5cb2c6133cf8a5772613.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-17

A technical report proposes a framework combining physics-informed neural networks (PINNs), full-matrix Gauss-Newton optimization, and multi-stage training to discover unstable self-similar singularities in fluid equations (CCF, IPM with boundary, Boussinesq with boundary). Each equation is rewritten in self-similar coordinates as a steady-state problem, with symmetries and far-field decay embedded in the network architecture and the scaling parameter λ optimized jointly, followed by linearized spectral analysis to count unstable modes. Key results include the first three unstable Boussinesq solutions (reported as the first smooth unstable self-similar solutions found in unforced incompressible fluid equations), three unstable IPM solutions, and a second unstable CCF solution with λ2=0.4703, pushing the CCF fractional dissipation singularity threshold to α≤1/(1+λ2)≈0.68; CCF stable and first unstable solutions achieve PDE residuals of O(10^-13), near double-precision machine precision. Empirical formulas are also given: λn~1/(1.4187n+1.0863)+1 for Boussinesq/Euler and λn~1/(1.1459n+0.9723) for IPM.

## Practical use

Shows how to use PINNs for high-precision particular-solution discovery rather than general PDE solving, including self-similar coordinate transforms, hard-coded symmetries and solution envelopes, full-matrix Gauss-Newton optimization (kfac-jax implementation), multi-stage training, and three methods for identifying λ (gradient training, λ inference, funnel inference). The discovered λ values and asymptotic formulas can serve as initializations for finding higher-order unstable solutions, and the O(10^-13) accuracy meets computer-assisted proof precision requirements.

## Evidence and limitations

Results are limited to equations with boundaries (CCF, IPM, Boussinesq); the unbounded 3D Euler and Navier-Stokes cases remain unsolved. The fourth Boussinesq unstable solution candidate is unverified with unreliable λ precision, the asymptotic relation for CCF is not established, and the report does not claim PINNs outperform baselines in efficiency or speed; rigorous proofs are in preparation and numerical results alone do not constitute mathematical proofs.

[Source](https://arxiv.org/pdf/2509.14185)
