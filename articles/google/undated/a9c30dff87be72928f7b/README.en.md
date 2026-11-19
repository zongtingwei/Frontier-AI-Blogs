# Why is Posterior Sampling Better than Optimism for Reinforcement Learning?

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1515da519279c1a6e25411d77fa82e61fa109d50b28aa5903bf85d205c373c05.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This report (Osband and Van Roy, ICML 2017) systematically compares Posterior Sampling Reinforcement Learning (PSRL) with optimism-in-the-face-of-uncertainty (OFU) algorithms such as UCRL2. It shows PSRL can be viewed as a 'randomized optimism' algorithm: Theorem 1 proves PSRL matches any standard OFU algorithm in Bayesian expected regret (within a factor of 2) at the computational cost of solving a single known MDP. The report argues OFU's rectangular confidence sets yield loose scaling in the number of states S and horizon H, that statistically matching OFU algorithms may be computationally intractable, and proves PSRL achieves a Bayesian regret bound of Õ(H√(SAT)) in finite-horizon episodic MDPs, improving the previous Õ(H√(S)AT) bound; it conjectures but does not prove Õ(√(HSAT)). Experiments on chain MDPs (N=2 to 100, up to ten million episodes, ten random seeds) and estimation experiments comparing UCRL2, Gaussian PSRL, and PSRL show empirical scaling consistent with Õ(HSAT), Õ(H√(SAT)), and Õ(√(HSAT)) respectively; the appendix compares BEB, BOLT, and other algorithms and examines prior sensitivity.

## Practical use

Useful for understanding why PSRL outperforms UCRL-type algorithms statistically and computationally, including the randomized-optimism framework, the geometric explanation of loose scaling from rectangular confidence sets, and the chain-MDP exploration benchmark design; the appendix's comparison algorithms (BEB, BOLT, Optimistic PSRL, confidence-set scaling) serve as experimental references for tabular RL exploration research.

## Evidence and limitations

The theoretical results cover only Bayesian expected regret for finite-horizon episodic tabular MDPs, with discounted and infinite-horizon cases unanalyzed; the authors note the finite tabular setting is not a reasonable model for most practical problems requiring state generalization, and the conjectured Õ(√(HSAT)) bound is unproven. Empirical results are based on specific chain and estimation MDPs and a few algorithm implementations and do not directly generalize to deep RL or other environments; Bartlett & Tewari's original lower-bound proof contains an error, with the strongest correct lower bound being Ω(√(HSAT)).

[Source](https://arxiv.org/pdf/1607.00215)
