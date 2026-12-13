# Emergent Complexity via Multi-Agent Competition

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/61868bb30e900cd0b72d7ec34202a05d1bd3f2272b6d549d8d28213397c2f299.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-14

This ICLR 2018 paper introduces four MuJoCo 3D competitive environments (Run to Goal, You Shall Not Pass, Sumo, and Kick and Defend) in which ant (12 DoF, 8 actuated joints) and humanoid (23 DoF, 17 actuated joints) agents compete 1v1. Training uses distributed PPO (Adam learning rate 0.001, γ=0.995, λ=0.95, 409600 samples per iteration), with MLP policies for Run to Goal and You Shall Not Pass and LSTM policies for Sumo and Kick and Defend. To handle sparse competitive rewards, an exploration reward from simple locomotion terms (roughly 10-15% of training) is annealed to zero, leaving only the sparse competitive reward; ablations show curriculum-trained agents clearly beat agents trained with dense rewards throughout, opponent sampling favors uniform sampling of full history (δ=0.0) for Ant and δ=0.5 for Humanoid (training only against the latest opponent is worst), and agents emerge with running, blocking, ducking, tackling, fake kicks, and limb-based defense despite no corresponding dense rewards. Ensemble training of multiple policies reduces opponent overfitting (markedly for humanoid, modestly for ant), environment randomization is introduced via curriculum, and Sumo agents transfer better to opponent-free wind-standing tasks (e.g., 123±57 vs 95±20 steps at 600 force).

## Practical use

Provides reproducible training details for multi-agent self-play RL: exploration reward annealing formula and schedule, opponent history sampling thresholds, environment randomization curriculum, and policy pool ensembling, useful for sparse-reward 1v1 adversarial training. The four environments and trained policy parameters are open-sourced on GitHub (openai/multiagent-competition) for reproducing behavior videos and control experiments.

## Evidence and limitations

Conclusions are limited to 1v1, two agent morphologies, and these four tasks, all in simulated physics with no real robots; emergent behaviors are shown mainly qualitatively via video without systematic quantitative metrics. Exploration reward weights were taken from prior work without tuning, ensembling gains vary by morphology, and the Sumo wind-transfer test used 200 episodes under specific force patterns only.

[Source](https://arxiv.org/pdf/1710.03748)
