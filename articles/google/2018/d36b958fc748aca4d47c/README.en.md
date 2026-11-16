# A Generalised Method for Empirical Game Theoretic Analysis

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/dcd67d4fd45877d0bf7249b2c4e8d015525af7255cf58f538a3d35ce59966ea8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-16

This technical report (Tuyls, Perolat, Lanctot, Leibo, Graepel, DeepMind, AAMAS 2018) extends Walsh et al.'s heuristic payoff table (meta-game) approach from symmetric games to two-population asymmetric games, providing theoretical guarantees. The core result is that Nash equilibria of a meta-game estimated from sampled data are 2ε-Nash equilibria of the true underlying game, where ε uniformly bounds estimated versus true payoffs; Hoeffding-based concentration inequalities give required sample sizes for batch and per-action uniform sampling settings. Meta-games use high-level policies as the strategy set, with replicator dynamics for evolutionary analysis and a counterpart-game decomposition theorem for the asymmetric case. Experiments cover symmetric meta-game analysis of seven AlphaGo variants plus Crazystone and Zen (α_rvp is a strong attractor and Nash equilibrium with confidence ≥0.78 at ε=0.15; no cyclic behavior among AlphaGo-only policies, but adding Zen creates the non-transitive cycle α_v > α_p > Zen > α_v), human Colonel Blotto data from Facebook (100 troops, 5 battlefields) showing transitive dynamics for strategies like [37,37,21,3,2] and cyclic behavior for some popular strategy combinations, and a PSRO-generated asymmetric 3×3 meta-game on Leduc Poker solved via counterpart decomposition to a unique pure Nash equilibrium ((1,0,0),(1,0,0)). The report notes sample requirements can be very high: with payoffs bounded in [-13,13] in the Leduc case, n=100 and ε=0.05 give only ~10^-8 confidence, requiring ~886×10^3 samples for 0.95 confidence.

## Practical use

Provides actionable approximation-error and sample-size bounds for empirical game-theoretic/meta-game analysis, indicating how trustworthy equilibrium conclusions from finite match data are; the counterpart-game decomposition offers a concrete workflow for asymmetric multi-agent games, and the three case studies (AlphaGo, Colonel Blotto, PSRO/Leduc) serve as method templates for diagnosing strategy strength, transitivity, and cyclic behavior with replicator dynamics phase plots.

## Evidence and limitations

The theoretical bounds assume bounded payoffs (analysis assumes [0,1]; the Leduc case is [-13,13]) and the resulting confidence can be extremely low at practical sample sizes, so large sampling is needed for small ε. The asymmetric analysis handles only two players/roles; AlphaGo and Colonel Blotto experiments use datasets from that era (early AlphaGo match records, Facebook's Project Waterloo data), the PSRO case is a small 3×3 meta-game from only the first few Leduc Poker epochs, and the report describes the experiments as illustrative demonstrations rather than a systematic evaluation at scale; cyclic-behavior conclusions rest on replicator dynamics over chosen three-strategy subspaces, not the full strategy space.

[Source](https://arxiv.org/pdf/1803.06376)
