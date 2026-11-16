---
article_id: 832998d807cf06688ef1
source_content_hash: adbc5b4e4b29147773c61f09d3f14517e87cc4958420b0889ea0f4721f167e72
source_summary_hash: fde028b973f7e7a535884bc621b25f6bcaaf39f29e6d4c2ff7863b1f4fbe08fd
generated_at: '2026-11-16T15:50:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: policies learned using InRL can overfit to the other agents’ policies
  during training
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: d063d8e75fb9d7406f6170d3f474a120e1f7825f7339b646e018b71fe7a9e393
---

# DeepMind PSRO Report: A Unified Game-Theoretic Approach to Multiagent Reinforcement Learning with Joint Policy Correlation Analysis

The report proposes a unified game-theoretic framework for multiagent reinforcement learning. The authors observe that independently trained (InRL) policies overfit to other agents' policies, and introduce Joint Policy Correlation (JPC) to quantify this: on the small2 map of the Laser Tag gridworld, InRL policies paired with other independently trained policies lose on average 34.2% of reward, with losses growing with map size and partial observability (71.7% on small4). The core algorithm, Policy Space Response Oracles (PSRO), uses deep RL (Reactor) to compute approximate best responses to opponent meta-policy mixtures, then solves meta-policies via Empirical Game-Theoretic Analysis (EGTA); it generalizes InRL, iterated best response, double oracle, and fictitious play. Meta-solvers tested include regret matching, Hedge, and newly proposed Projected Replicator Dynamics (PRD), with an exploration parameter γ ensuring full support of the mixture. A parallelized variant, Deep Cognitive Hierarchy (DCH), uses decoupled meta-solvers (decoupled PRD, decoupled regret matching, Exp3), reducing space complexity from K^n to O(n²K²). Experiments cover partially observable gridworld coordination games (Laser Tag, Gathering, Pathfind) and Leduc Poker (2 and 3 players, using a harder illegal-action penalty variant): DCH reduces JPC loss in Laser Tag by 28.7%–56.7%; in Leduc, PSRO/DCH converge faster initially than NFSP and exploit fixed opponents (random, cfr500) better, but NFSP later reaches lower NashConv exploitability; the meta-policy mixture clearly outperforms a single top-level policy at execution time.

## Practical use

Useful for understanding quantification of policy overfitting in MARL (the JPC matrix) and PSRO/DCH algorithm design, and for choosing hyperparameters such as the meta-solver, exploration parameter γ, and number of levels based on experiments (e.g., γ=0.4 gave the best NashConv; levels 5 and 10 reduced JPC similarly). It also serves as a theoretical reference for placing classic algorithms like double oracle and fictitious play in a unified framework.

## Evidence and limitations

Results are limited to the two tested environment families: small gridworld coordination games and Leduc Poker (with a harder illegal-action variant than prior work; CFR and exploitability were computed on the original game separately). The JPC issue was not observed in Gathering and Pathfind; DCH approximates PSRO and its asynchronous updates limited two-player Leduc convergence accuracy; meta-solver effectiveness varies by task, so conclusions are not guaranteed to generalize to other games or large-scale settings.

[Source](https://arxiv.org/pdf/1711.00832)
