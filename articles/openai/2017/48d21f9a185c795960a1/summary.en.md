---
article_id: 48d21f9a185c795960a1
source_content_hash: a1bdccc1717c8e21ddefbb54ad8c5050cedeb110afd77e3e7f0cebfdd5cb6d40
source_summary_hash: 440b156590ff9a07790c0c4c89005a586713ed552c059d71f047b195596561f0
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To learn several skills at the same time, we propose to use Stochastic
  Neural Networks (SNNs),
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 42c3c36ff426af457301c978c561b0fe586c8b33c53c7851f4fdfa7e85429c06
---

# Hierarchical Reinforcement Learning with Reusable Skills Learned by Stochastic Neural Networks

The report proposes learning diverse skills with proxy rewards in a simple environment, then freezing the low-level policy and training a high-level manager for each sparse-reward task; a stochastic neural network combines a categorical latent variable with observations bilinearly, holds that variable fixed throughout each pretraining trajectory, and encourages behavioral diversity with a mutual-information reward linking it to center-of-mass position, with TRPO used in both stages. Swimmer experiments learn six skills using the same pretraining sample budget for one stochastic network as for one ordinary policy: bilinear integration produces both forward and backward skills in 80% of runs, rising to 100% with the mutual-information reward; hierarchical policies expand exploration and accelerate learning across four mazes and a food-gathering task, where the additional reward improves mean return and reduces variability, although it does not help in every maze. The main learning curves aggregate five pretraining runs with two downstream runs each, totaling ten runs; the appendix reports transfer results on Snake and failures on Ant, which falls when skill switches place it in states unfamiliar to the new skill, indicating that benefits depend on skill coverage and switching stability.

## Practical use

The work offers an implementation approach for learning a skill library in a shared network, reducing skill overlap through mutual information, and improving sparse-reward exploration through temporal abstraction. Its ablations and failure cases can inform evaluations of skill diversity, transfer efficiency, and switching robustness.

## Evidence and limitations

Evidence comes from simulated control tasks that share an action space and the structure of the robot's own state, while proxy rewards and the state variables used for mutual information still require domain-specific choices. Downstream skills remain frozen, switching intervals are fixed, and the manager observes only at switching times; some pretraining seeds lack essential movements and cannot solve the mazes, and general effectiveness on real robots or in dynamic environments is unproven.

[Source](https://arxiv.org/pdf/1704.03012)
