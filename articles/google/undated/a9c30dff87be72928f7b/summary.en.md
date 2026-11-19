---
article_id: a9c30dff87be72928f7b
source_content_hash: d90b3333824438adb56b41f20108a7cb5af07fb950c07d9a84517a11b8de16bc
source_summary_hash: f39c6819a6c55a21bf25bbcd19090280950b14e4c06370ea7bf043297cad601b
generated_at: '2026-11-19T05:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Why is Posterior Sampling Better than Optimism for Reinforcement Learning?
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:52:19+00:00'
  input_hash: 9c3ed479dd8adbc8bdb9d090c3d412ac67c7c219204b9da2f8f3fd19fd4a881b
---

# Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

This report (Osband and Van Roy, ICML 2017) systematically compares Posterior Sampling Reinforcement Learning (PSRL) with optimism-in-the-face-of-uncertainty (OFU) algorithms such as UCRL2. It shows PSRL can be viewed as a 'randomized optimism' algorithm: Theorem 1 proves PSRL matches any standard OFU algorithm in Bayesian expected regret (within a factor of 2) at the computational cost of solving a single known MDP. The report argues OFU's rectangular confidence sets yield loose scaling in the number of states S and horizon H, that statistically matching OFU algorithms may be computationally intractable, and proves PSRL achieves a Bayesian regret bound of Õ(H√(SAT)) in finite-horizon episodic MDPs, improving the previous Õ(H√(S)AT) bound; it conjectures but does not prove Õ(√(HSAT)). Experiments on chain MDPs (N=2 to 100, up to ten million episodes, ten random seeds) and estimation experiments comparing UCRL2, Gaussian PSRL, and PSRL show empirical scaling consistent with Õ(HSAT), Õ(H√(SAT)), and Õ(√(HSAT)) respectively; the appendix compares BEB, BOLT, and other algorithms and examines prior sensitivity.

## Practical use

Useful for understanding why PSRL outperforms UCRL-type algorithms statistically and computationally, including the randomized-optimism framework, the geometric explanation of loose scaling from rectangular confidence sets, and the chain-MDP exploration benchmark design; the appendix's comparison algorithms (BEB, BOLT, Optimistic PSRL, confidence-set scaling) serve as experimental references for tabular RL exploration research.

## Evidence and limitations

The theoretical results cover only Bayesian expected regret for finite-horizon episodic tabular MDPs, with discounted and infinite-horizon cases unanalyzed; the authors note the finite tabular setting is not a reasonable model for most practical problems requiring state generalization, and the conjectured Õ(√(HSAT)) bound is unproven. Empirical results are based on specific chain and estimation MDPs and a few algorithm implementations and do not directly generalize to deep RL or other environments; Bartlett & Tewari's original lower-bound proof contains an error, with the strongest correct lower bound being Ω(√(HSAT)).

[Source](https://arxiv.org/pdf/1607.00215)
