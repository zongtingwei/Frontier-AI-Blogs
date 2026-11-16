---
article_id: b4a347fb1e8fafa250d5
source_content_hash: ad3f72fdc05d162fcd1d4417779c2e22ed1bc9e1a4cefecaeee798a98c686703
source_summary_hash: 7c133a7c708693617b00897ae685570d0e0da04042099ff10615e3208f48998b
generated_at: '2026-11-16T15:51:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We show that twice the knot signature and the natural slope differ
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: dc6af1d3ff6442cf6b56a07048a9faa12bb69acc85fcb76309805d8300876cc1
---

# The Signature and Cusp Geometry of Hyperbolic Knots: Discovery and Proof of the Natural Slope Invariant

The report introduces a new real-valued geometric invariant of hyperbolic knots, the natural slope, defined as slope(K) = Re(λ/µ), measuring how far the parallelogram formed by meridional and longitudinal translations on the cusp torus deviates from a right angle. The relationship was first found via machine learning in scatter plots of knot invariants: a strong nonlinear correlation between the knot signature σ(K) and Re(µ), then a strong linear correlation between the natural slope and 2σ(K). The report proves Theorem 1.1: there exists a constant c1 with |2σ(K) − slope(K)| ≤ c1·vol(K)·inj(K)⁻³ (experiments suggest c1 = 0.3 may suffice, with observed maximum 0.234). Since twisted 3-strand knot families show a linear bound in vol(K) alone is impossible (Corollary 5.1), a refined Theorem 1.3 without injectivity radius is given: σ(K) differs from slope(K)/2 minus a correction term κ(p,q), determined by twisting parameters of short geodesics with odd winding number around the knot, by at most c4·vol(K). The proof constructs an unoriented spanning surface with boundary slope near the natural slope and Euler characteristic bounded by vol(K)·inj(K)⁻³ (Theorem 1.7), combined with the Gordon–Litherland theorem and the Goeritz matrix to compute the signature. Applications include Dehn surgery: exceptional slopes concentrate in a short interval near −2σ(K) (e.g., the 7 exceptional slopes of 12n242 lie in [16,20]), and a purely hyperbolic lower bound on topological 4-ball genus: g4top(K) ≥ |slope(K)|/4 − (c1/4)·vol(K)·inj(K)⁻³.

## Practical use

It offers a complete case study of machine-learning-assisted theorem discovery in low-dimensional topology: from scatter-plot observations on SnapPy/Regina data, to rigorous proofs of hyperbolic-geometric bounds on |2σ(K) − slope(K)|, to concrete applications in locating Dehn surgery exceptional slopes and lower bounds on 4-ball genus. The report includes a full triangulation-construction proof and a recursive definition of the correction term κ(p,q), useful for studying links between cusp geometry and 4-dimensional invariants.

## Evidence and limitations

All theorems apply only to hyperbolic knots in the 3-sphere (not torus or satellite knots); the injectivity radius term in Theorem 1.1 cannot be removed (Corollary 5.1 gives counterexample families). The constant c1 = 0.3 is only an experimental conjecture (based on a maximum observed value of 0.234 from a specific braid knot class), not a proven result. Conjectures 7.3 and 7.4 on random knots (|2σ − slope| ≤ b·√vol + c holding asymptotically almost surely) are conjectures with only heuristic arguments, and machine learning was used only to discover correlations, with final results established by traditional proofs.

[Source](https://arxiv.org/pdf/2111.15323)
