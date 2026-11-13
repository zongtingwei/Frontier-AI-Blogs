# Technical Report: HAWK-n Key Recovery Reduces to SVP in Dimension n/2 + 1

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/056faead316ea9a8eb01000cb9c548e79e21ad09a0684c3d52bbc1093183ac89.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report presents a key-recovery attack on HAWK, a lattice signature scheme and third-round candidate in NIST's post-quantum signature competition: starting from the public key Q=B*B, it uses the nontrivial Galois involution τ:ζ→−ζ to construct a rank-n τ-cocycle lattice Λ, where n is the ring degree, and proves it is isomorphic to the nearly hypercubic lattice √(n/4)·Z^(n/2+1)⊕√(n/2)·Z^(n/2−1). The secret cocycle Vτ=B⁻¹τ(B) is a shortest vector whose length is independent of the key distribution, and Ducas block reduction followed by van Gent–Pulles descent recovers an equivalent key, yielding an unconditional, deterministic polynomial-time reduction requiring only poly(n) exact SVP oracle calls in dimensions at most n/2+1; under the specification's gate-count model, the estimated key-recovery cost falls from 2^150 to at most 2^108 for HAWK-512 and from 2^288 to at most 2^182 for HAWK-1024. The authors implemented an end-to-end attack that fully recovered a HAWK-256 key within hours on one 96-core server, but did not experimentally attack HAWK-512, whose proven oracle dimension is 257; the attack does not apply to Falcon or conductors with cyclic (Z/m)×, namely m=p^k or 2p^k.

## Practical use

The report supports assessment of the security limits of HAWK-like, module-LIP-based lattice signatures through its full mathematical construction in Sections 4–6, cost accounting in Table 1, and open-source end-to-end attack and stepwise verification scripts. Researchers can use these materials to recheck HAWK parameter estimates, verify the applicability conditions of the τ-cocycle method, and understand why the construction does not transfer to NTRU-type schemes such as Falcon, as explained in Appendix F.

## Evidence and limitations

The 2^108 and 2^182 gate estimates depend on the AGPS20 model and heuristics including dimensions-for-free, with both sides counting only SVP oracle calls and excluding polynomial-time arithmetic, memory access, and progress factors; Appendix C's GSA-intersect estimate for the τ-cocycle attack on HAWK-512—approximately 2^80.8 gates at block size 205—is not simulator-calibrated, since the ±10 calibration applies only to the key lattice, and must be distinguished from its separate c-cocycle estimates for conductors where the construction fails, with block sizes around 0.69–0.73 times β_key. Actual recovery experiments cover only HAWK-256 and replace the provable LIP solver with heuristic lattice reduction; the report states that most mathematical discoveries in the paper were AI-assisted.

[Source](https://assets.claude.com/e8d50c167ad47beeb03d6109a4a484be95cb38ea.pdf)
