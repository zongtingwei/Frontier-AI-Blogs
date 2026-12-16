---
article_id: 1b922ddf9e0b46f3ae3a
source_content_hash: cc83e9a951be9620436b99569be2c87b9e8f5f8ac098caa2d89965e67f41ba17
source_summary_hash: 5402f435763712170dfcc7926f08d3a4baee488c7d0a2644e651a75b2ccd2a3b
generated_at: '2026-12-16T04:07:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we generalize both families by introducing a symmetry-breaking parameter
  into each of the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: 5f9a311ee805ca5a10e1682cbcc1308b675ad50c0191c40740842100b4536d75
---

# Analytic non-axisymmetric 3D MHD equilibria without stellarator symmetry

The report (arXiv:2610.07304) constructs two analytic solution families of 3D ideal MHD equilibria that break stellarator symmetry, generalizing Landreman's two stellarator-symmetric solutions. The first family adds a z-odd term to a Solov'ev equilibrium and applies a horizontal stretch, yielding a family with constant rotational transform ι=2; introducing an asymmetry parameter τ0 makes the magnetic axis' horizontal projection an ellipse with a vertical phase shift, and this family is ideally MHD interchange-unstable due to lacking magnetic shear and magnetic well. The second family takes the integration constant of the horizontal magnetic field as complex in an elliptic-coordinate solution, with the imaginary part τ1 acting as a symmetry-breaking phase shift; the magnetic axis is unchanged, the rotational transform is sheared, decreases monotonically with |τ1| and can reverse shear sign, and by parameter regime this family can satisfy or violate the Mercier stability criterion. The report also extends both families to anisotropic pressure via a pressure-rescaling method and benchmarks three representative configurations with the DESC solver (version 0.17.3), with errors decaying exponentially with spectral resolution. The work was partly assisted by a Gemini 4 agent, with all derivations independently rechecked by the author symbolically.

## Practical use

Provides closed-form verification benchmarks in the non-stellarator-symmetric regime for 3D MHD equilibrium solvers such as VMEC, SPEC, and DESC, directly usable to test solver convergence over the full asymmetric Fourier solution space; the anisotropic-pressure solutions in Appendix A can validate solvers supporting pressure anisotropy.

## Evidence and limitations

Results are limited to analytic construction and numerical verification of ideal MHD static equilibria, not real plasma experiments; the ι=2 family is proven unconditionally interchange-unstable and serves only for code validation; the sheared family's rotational transform equation (22) has no closed-form solution, so ι(ψ) requires numerical integration; the Mercier stability analysis only delineates stability by parameter region and does not constitute validation for actual device design.

[Source](https://arxiv.org/pdf/2610.07304)
