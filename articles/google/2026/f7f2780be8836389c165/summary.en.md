---
article_id: f7f2780be8836389c165
source_content_hash: 68a1820c4c494a625e79fee1383e72baea4c932bdc754d63e9d11cfab02f86c3
source_summary_hash: e682f9ff47da5f8bb8f7d3d443f239265d9695d9d096d3cd6c3995cfd1b2318b
generated_at: '2026-12-16T04:07:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: at V = 0 it is thermally stable below a critical temperature Tc > 0
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:52+00:00'
  input_hash: 57dbe8e24bf6db96000b2cb784e064be645e84195ae2f249d2cc16b9f358d8de
---

# Robust Passive Quantum Memory in Three Dimensions, Part I: Thermal and Zero-Temperature Perturbative Stability

This technical report (Part I) addresses the long-standing question, open since Kitaev, of whether a 3D geometrically local, bounded-degree quantum many-body system can passively protect encoded quantum information. Building on the multiscale welded-code architecture of Balasubramanian, Davydova, and Lin (BDL), the authors replace the two-layer cylindrical-star welding gadget with three horizontal layers per welding step, constructing a family of bounded-geometry three-layer welded stabilizer codes (check weight ≤ 8, interaction range 8, density ≤ 6.6×10^10 per unit ball) and proving stability independently along two boundary axes of the perturbation-temperature phase diagram: (1) at V=0 and 0<T<Tc, under Gibbs states and Markovian Davies heat baths, they obtain a macroscopic free-energy barrier ΔF=Ω(N^η) and stretched-exponential memory lifetime τ=exp(Ω(N^η)); (2) at T=0, for any weak quantum perturbation V with couplings ≤ J0 decaying superpolynomially with range, they preserve an Ω(1) bulk spectral gap (ΔE≥1/2), superpolynomially small ground-state splitting, and superpolynomially long memory lifetime of quasi-local dressed logical observables under closed-system evolution. Core tools include a linearly amplified Relative Cone Acyclicity (RCA) relaxation of the local topological order criterion, scale-matched coarse graining, a multiscale syndrome-only single-logical-qubit cluster decoder (avoiding cascading physical error chains), band-limited spectral filtering, and a central-ball telescope expansion with quasi-adiabatic continuation. The existence claim of main Theorem 7.5 has been machine-verified in Lean 4; the interior region with both T>0 and V≠0 is deferred to Part II.

## Practical use

It provides a rigorous boundary-axis proof of the theoretical limits of 3D self-correcting quantum memory. Readers can learn how linearized TQO-2 (RCA) replaces constant-neighborhood criteria, how scale-matched coarse graining avoids fixed-radius blowup, how a syndrome-only decoder sidesteps discontinuities in multiscale error chains caused by layer-0 vertex walks, the standard perturbative stability stack of quasi-adiabatic continuation plus spectral-gap bootstrapping, and—via the Lean 4 formalization mapping in Appendix A—an auditable reference for machine-verifying quantum many-body theorems.

## Evidence and limitations

The results are existence proofs, not implementable schemes: coordinate decluttering relies on a randomized Lovász Local Lemma with scale factor Λ=5.4×10^24, density cap 6.6×10^10 per unit ball, local dimension dloc=2^(6.6×10^10) (on the order of 10^(2×10^10), not decomposable into spin-1/2 sublattices), critical inverse temperature βc≳10^51, and barrier exponent η≈1.19×10^-3 (so (L^3)^η=10 requires L~10^281), leaving physical realizability doubtful. The zero-temperature result only covers superpolynomially decaying perturbations f∈Dsuper; the full finite-range positive-temperature phase diagram (T>0, V≠0) is deferred to Part II and not proven here, the heat bath is restricted to single-site Davies generators with KMS detailed balance and bounded coupling rates, and the Lean formalization covers only the existence path of two challenging theorems, not a clause-by-clause equivalence with all statements of the paper.

[Source](https://arxiv.org/pdf/2611.21749)
