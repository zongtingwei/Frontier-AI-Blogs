---
article_id: ae7a9ffd8a6b5a80ba72
source_content_hash: a6dcaeddf7fc032508419c10807c8c077936ded899602309a06be64a37271832
source_summary_hash: 83d1452c9410fe4a254d5c87d37477c8adce760652dfb1e531c2fefb02cea032
generated_at: '2026-12-13T13:07:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we point out that a competitive multi-agent environment trained with
  self-play can produce behaviors that are far more complex than the environment itself
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:22+00:00'
  input_hash: 1aa3e1a55c6890a5daa1403ed99c47f88d14b710a6a7800469095cc2b706643f
---

# Emergent Complexity via Multi-Agent Competition

This ICLR 2018 paper introduces four MuJoCo 3D competitive environments (Run to Goal, You Shall Not Pass, Sumo, and Kick and Defend) in which ant (12 DoF, 8 actuated joints) and humanoid (23 DoF, 17 actuated joints) agents compete 1v1. Training uses distributed PPO (Adam learning rate 0.001, γ=0.995, λ=0.95, 409600 samples per iteration), with MLP policies for Run to Goal and You Shall Not Pass and LSTM policies for Sumo and Kick and Defend. To handle sparse competitive rewards, an exploration reward from simple locomotion terms (roughly 10-15% of training) is annealed to zero, leaving only the sparse competitive reward; ablations show curriculum-trained agents clearly beat agents trained with dense rewards throughout, opponent sampling favors uniform sampling of full history (δ=0.0) for Ant and δ=0.5 for Humanoid (training only against the latest opponent is worst), and agents emerge with running, blocking, ducking, tackling, fake kicks, and limb-based defense despite no corresponding dense rewards. Ensemble training of multiple policies reduces opponent overfitting (markedly for humanoid, modestly for ant), environment randomization is introduced via curriculum, and Sumo agents transfer better to opponent-free wind-standing tasks (e.g., 123±57 vs 95±20 steps at 600 force).

## Practical use

Provides reproducible training details for multi-agent self-play RL: exploration reward annealing formula and schedule, opponent history sampling thresholds, environment randomization curriculum, and policy pool ensembling, useful for sparse-reward 1v1 adversarial training. The four environments and trained policy parameters are open-sourced on GitHub (openai/multiagent-competition) for reproducing behavior videos and control experiments.

## Evidence and limitations

Conclusions are limited to 1v1, two agent morphologies, and these four tasks, all in simulated physics with no real robots; emergent behaviors are shown mainly qualitatively via video without systematic quantitative metrics. Exploration reward weights were taken from prior work without tuning, ensembling gains vary by morphology, and the Sumo wind-transfer test used 200 episodes under specific force patterns only.

[Source](https://arxiv.org/pdf/1710.03748)
