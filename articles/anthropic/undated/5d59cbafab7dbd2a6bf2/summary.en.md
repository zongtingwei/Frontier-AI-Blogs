---
article_id: 5d59cbafab7dbd2a6bf2
source_content_hash: 219cb9732a3dbb18f155861bb2349f170b1224c66750c162bb27337b2ccd5bac
source_summary_hash: 7f5ec1a26aee1cd2930516590b02f188e7a963305ebe9ccbf83a0d2c9a2f81e8
generated_at: '2026-11-13T15:31:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the attack lowers the key-recovery cost of HAWK-512 from 2150 to 2108
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: 568bb368109f315914b2b1ed6d77c95302285870640e0320c8762d002377cdab
---

# Technical Report: HAWK-n Key Recovery Reduces to SVP in Dimension n/2 + 1

The report presents a key-recovery attack on HAWK, a lattice signature scheme and third-round candidate in NIST's post-quantum signature competition: starting from the public key Q=B*B, it uses the nontrivial Galois involution τ:ζ→−ζ to construct a rank-n τ-cocycle lattice Λ, where n is the ring degree, and proves it is isomorphic to the nearly hypercubic lattice √(n/4)·Z^(n/2+1)⊕√(n/2)·Z^(n/2−1). The secret cocycle Vτ=B⁻¹τ(B) is a shortest vector whose length is independent of the key distribution, and Ducas block reduction followed by van Gent–Pulles descent recovers an equivalent key, yielding an unconditional, deterministic polynomial-time reduction requiring only poly(n) exact SVP oracle calls in dimensions at most n/2+1; under the specification's gate-count model, the estimated key-recovery cost falls from 2^150 to at most 2^108 for HAWK-512 and from 2^288 to at most 2^182 for HAWK-1024. The authors implemented an end-to-end attack that fully recovered a HAWK-256 key within hours on one 96-core server, but did not experimentally attack HAWK-512, whose proven oracle dimension is 257; the attack does not apply to Falcon or conductors with cyclic (Z/m)×, namely m=p^k or 2p^k.

## Practical use

The report supports assessment of the security limits of HAWK-like, module-LIP-based lattice signatures through its full mathematical construction in Sections 4–6, cost accounting in Table 1, and open-source end-to-end attack and stepwise verification scripts. Researchers can use these materials to recheck HAWK parameter estimates, verify the applicability conditions of the τ-cocycle method, and understand why the construction does not transfer to NTRU-type schemes such as Falcon, as explained in Appendix F.

## Evidence and limitations

The 2^108 and 2^182 gate estimates depend on the AGPS20 model and heuristics including dimensions-for-free, with both sides counting only SVP oracle calls and excluding polynomial-time arithmetic, memory access, and progress factors; Appendix C's GSA-intersect estimate for the τ-cocycle attack on HAWK-512—approximately 2^80.8 gates at block size 205—is not simulator-calibrated, since the ±10 calibration applies only to the key lattice, and must be distinguished from its separate c-cocycle estimates for conductors where the construction fails, with block sizes around 0.69–0.73 times β_key. Actual recovery experiments cover only HAWK-256 and replace the provable LIP solver with heuristic lattice reduction; the report states that most mathematical discoveries in the paper were AI-assisted.

[Source](https://assets.claude.com/e8d50c167ad47beeb03d6109a4a484be95cb38ea.pdf)
