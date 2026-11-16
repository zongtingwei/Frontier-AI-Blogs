---
article_id: b49d5f67af33d2c133ea
source_content_hash: c51537d5b81676181fc7a6577ab2ee02c5cf82702bf0b56465939a27651c0bf4
source_summary_hash: aa3404a623e6e58733c4fec2021a032f8524c87489701d337422653f3c569d3e
generated_at: '2026-11-16T15:49:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we present multiple new, unstable self-similar solutions for the incompressible
  porous media equation and the 3D Euler equation with boundary
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T16:00:45+00:00'
  input_hash: 52ab635e2e5e516528d1f9c51a18f605483b3ed004f9a495d87b99dc06a84515
---

# Discovery of Unstable Singularities

A technical report proposes a framework combining physics-informed neural networks (PINNs), full-matrix Gauss-Newton optimization, and multi-stage training to discover unstable self-similar singularities in fluid equations (CCF, IPM with boundary, Boussinesq with boundary). Each equation is rewritten in self-similar coordinates as a steady-state problem, with symmetries and far-field decay embedded in the network architecture and the scaling parameter λ optimized jointly, followed by linearized spectral analysis to count unstable modes. Key results include the first three unstable Boussinesq solutions (reported as the first smooth unstable self-similar solutions found in unforced incompressible fluid equations), three unstable IPM solutions, and a second unstable CCF solution with λ2=0.4703, pushing the CCF fractional dissipation singularity threshold to α≤1/(1+λ2)≈0.68; CCF stable and first unstable solutions achieve PDE residuals of O(10^-13), near double-precision machine precision. Empirical formulas are also given: λn~1/(1.4187n+1.0863)+1 for Boussinesq/Euler and λn~1/(1.1459n+0.9723) for IPM.

## Practical use

Shows how to use PINNs for high-precision particular-solution discovery rather than general PDE solving, including self-similar coordinate transforms, hard-coded symmetries and solution envelopes, full-matrix Gauss-Newton optimization (kfac-jax implementation), multi-stage training, and three methods for identifying λ (gradient training, λ inference, funnel inference). The discovered λ values and asymptotic formulas can serve as initializations for finding higher-order unstable solutions, and the O(10^-13) accuracy meets computer-assisted proof precision requirements.

## Evidence and limitations

Results are limited to equations with boundaries (CCF, IPM, Boussinesq); the unbounded 3D Euler and Navier-Stokes cases remain unsolved. The fourth Boussinesq unstable solution candidate is unverified with unreliable λ precision, the asymptotic relation for CCF is not established, and the report does not claim PINNs outperform baselines in efficiency or speed; rigorous proofs are in preparation and numerical results alone do not constitute mathematical proofs.

[Source](https://arxiv.org/pdf/2509.14185)
