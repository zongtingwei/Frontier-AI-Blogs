---
article_id: d36b958fc748aca4d47c
source_content_hash: 52449ed804a1f5366f4bdd9e0a117e9a7ce966a9ea2ede719d5337ab01034e4c
source_summary_hash: 3c2e0d97fba68fff4047623ded3378a59b5355cf87d55506d2528660f8c15866
generated_at: '2026-11-16T15:50:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: this work proves that if x, y is a Nash equilibrium of the bimatrix
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: c500bdf7ff6428ba8dfb47a030dd6d53dd5cad112927024bb7fb93712bb6c311
---

# A Generalised Method for Empirical Game Theoretic Analysis

This technical report (Tuyls, Perolat, Lanctot, Leibo, Graepel, DeepMind, AAMAS 2018) extends Walsh et al.'s heuristic payoff table (meta-game) approach from symmetric games to two-population asymmetric games, providing theoretical guarantees. The core result is that Nash equilibria of a meta-game estimated from sampled data are 2ε-Nash equilibria of the true underlying game, where ε uniformly bounds estimated versus true payoffs; Hoeffding-based concentration inequalities give required sample sizes for batch and per-action uniform sampling settings. Meta-games use high-level policies as the strategy set, with replicator dynamics for evolutionary analysis and a counterpart-game decomposition theorem for the asymmetric case. Experiments cover symmetric meta-game analysis of seven AlphaGo variants plus Crazystone and Zen (α_rvp is a strong attractor and Nash equilibrium with confidence ≥0.78 at ε=0.15; no cyclic behavior among AlphaGo-only policies, but adding Zen creates the non-transitive cycle α_v > α_p > Zen > α_v), human Colonel Blotto data from Facebook (100 troops, 5 battlefields) showing transitive dynamics for strategies like [37,37,21,3,2] and cyclic behavior for some popular strategy combinations, and a PSRO-generated asymmetric 3×3 meta-game on Leduc Poker solved via counterpart decomposition to a unique pure Nash equilibrium ((1,0,0),(1,0,0)). The report notes sample requirements can be very high: with payoffs bounded in [-13,13] in the Leduc case, n=100 and ε=0.05 give only ~10^-8 confidence, requiring ~886×10^3 samples for 0.95 confidence.

## Practical use

Provides actionable approximation-error and sample-size bounds for empirical game-theoretic/meta-game analysis, indicating how trustworthy equilibrium conclusions from finite match data are; the counterpart-game decomposition offers a concrete workflow for asymmetric multi-agent games, and the three case studies (AlphaGo, Colonel Blotto, PSRO/Leduc) serve as method templates for diagnosing strategy strength, transitivity, and cyclic behavior with replicator dynamics phase plots.

## Evidence and limitations

The theoretical bounds assume bounded payoffs (analysis assumes [0,1]; the Leduc case is [-13,13]) and the resulting confidence can be extremely low at practical sample sizes, so large sampling is needed for small ε. The asymmetric analysis handles only two players/roles; AlphaGo and Colonel Blotto experiments use datasets from that era (early AlphaGo match records, Facebook's Project Waterloo data), the PSRO case is a small 3×3 meta-game from only the first few Leduc Poker epochs, and the report describes the experiments as illustrative demonstrations rather than a systematic evaluation at scale; cyclic-behavior conclusions rest on replicator dynamics over chosen three-strategy subspaces, not the full strategy space.

[Source](https://arxiv.org/pdf/1803.06376)
