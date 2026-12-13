---
article_id: f201fd36f89d3f6b7e1e
source_content_hash: c0d7d7b6073a180837efc6fda33e98081c8097de4ffe0e95531a6a3f57cff144
source_summary_hash: f016b5f34ce6643e08e2ac5167cbfc089ccdd1a80bcbe4d96cda44b14451705f
generated_at: '2026-12-13T13:06:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: meta-learning enables significantly more efficient adaptation than
  reactive baselines in the few-shot regime
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:07+00:00'
  input_hash: 9e0bc273f3a8550fcc5ba7a15f6835da35c90ce7709da85493a6bb09b2830189
---

# Continuous Adaptation via Meta-Learning in Nonstationary and Competitive Environments (RoboSumo, ICLR 2018)

This report frames continual adaptation in nonstationary environments as learning-to-learn, extending MAML to reinforcement learning by treating nonstationary environments as sequentially correlated task distributions on a Markov chain: it meta-learns initial policy parameters θ and adaptation step size α so the policy predicts and adapts to environment changes from prior-task experience, using importance weights to correct reused old experience when computing meta-updates at execution time. Evaluation on MuJoCo covers nonstationary hexapod locomotion (training on 12 leg-failure configurations, testing 3 held-out ones) and the competitive multi-agent RoboSumo environment with iterated adaptation games (Ant, Bug, and Spider body types, 100 rounds per game, 3 episodes of 500 steps per round). In the few-shot regime, meta-learning adaptation clearly outperforms no-adaptation, RL2 implicit adaptation, and PPO-tracking baselines: in locomotion the meta-updated policy achieves its highest reward at episodes 6–7, and in RoboSumo win rates steadily rise within about 100 episodes against opponents improving via self-play while baselines often decline; meta-learned agents also win in a TrueSkill ranking of 105 agents and a 10-generation evolution experiment with 1,050 agents. However, with abundant data (more than 50 episodes per round), tracking can learn to compete against unseen opponents and the fixed 3-step meta-update advantage stops growing, indicating an inductive bias introduced during training.

## Practical use

A useful reference for nonstationary RL and few-shot adaptation research: it provides a full probabilistic derivation of MAML for the RL setting, the meta-policy gradient theorem, pseudocode for both training and execution algorithms, and details of the RoboSumo environment (observation/action dimensions, reward shaping, calibration), enabling reproduction or design of similar continual-adaptation benchmarks.

## Evidence and limitations

Findings are limited to simulated MuJoCo hexapod locomotion and RoboSumo adversarial tasks; the meta-update is fixed at 3 gradient steps and its advantage disappears in data-rich scenarios with over 50 episodes per round. Training requires second derivatives (roughly an order of magnitude slower than baselines), relies on dense reward signals (the authors note it is hard to apply to sparse rewards), and is sensitive to large distribution shifts (training can diverge when opponents update more than 4 steps per iteration).

[Source](https://arxiv.org/pdf/1710.03641)
