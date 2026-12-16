# Analytic non-axisymmetric 3D MHD equilibria without stellarator symmetry

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/8d07b62507f91dc7ec3120eec7baf3f21cc32030c52def9ae85682a1b8ca6a63.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-14

The report (arXiv:2610.07304) constructs two analytic solution families of 3D ideal MHD equilibria that break stellarator symmetry, generalizing Landreman's two stellarator-symmetric solutions. The first family adds a z-odd term to a Solov'ev equilibrium and applies a horizontal stretch, yielding a family with constant rotational transform ι=2; introducing an asymmetry parameter τ0 makes the magnetic axis' horizontal projection an ellipse with a vertical phase shift, and this family is ideally MHD interchange-unstable due to lacking magnetic shear and magnetic well. The second family takes the integration constant of the horizontal magnetic field as complex in an elliptic-coordinate solution, with the imaginary part τ1 acting as a symmetry-breaking phase shift; the magnetic axis is unchanged, the rotational transform is sheared, decreases monotonically with |τ1| and can reverse shear sign, and by parameter regime this family can satisfy or violate the Mercier stability criterion. The report also extends both families to anisotropic pressure via a pressure-rescaling method and benchmarks three representative configurations with the DESC solver (version 0.17.3), with errors decaying exponentially with spectral resolution. The work was partly assisted by a Gemini 4 agent, with all derivations independently rechecked by the author symbolically.

## Practical use

Provides closed-form verification benchmarks in the non-stellarator-symmetric regime for 3D MHD equilibrium solvers such as VMEC, SPEC, and DESC, directly usable to test solver convergence over the full asymmetric Fourier solution space; the anisotropic-pressure solutions in Appendix A can validate solvers supporting pressure anisotropy.

## Evidence and limitations

Results are limited to analytic construction and numerical verification of ideal MHD static equilibria, not real plasma experiments; the ι=2 family is proven unconditionally interchange-unstable and serves only for code validation; the sheared family's rotational transform equation (22) has no closed-form solution, so ι(ψ) requires numerical integration; the Mercier stability analysis only delineates stability by parameter region and does not constitute validation for actual device design.

[Source](https://arxiv.org/pdf/2610.07304)
