# Distral: Robust Multitask Reinforcement Learning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/573f4e0d85eca7203866cf07e6b29e3757b4b9a2480e325b1a1eb4715f494881.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-07-13

Distral (Distill & transfer learning) is a multitask RL framework that shares a distilled policy π0 rather than network parameters: each task policy is KL-regularized toward the shared distilled policy, which is updated as the centroid of the task policies, all derived from a joint objective. The objective combines expected return with KL and entropy regularization (coefficients α, β); the entropy term prevents task policies from converging prematurely to greedy behavior, preserving exploration when rewards are sparse. In the tabular case the authors alternate soft Q-learning with policy distillation, in the deep case they use a joint stochastic policy-gradient update, and they propose a two-column parameterization to speed transfer. Experiments first validate in a two-room gridworld that the distilled policy learns robust corridor-crossing behavior, then compare against three A3C baselines on three DeepMind Lab 3D task suites (8 Maze, 4 Navigation, 8 Laser-tag), using 32 workers per task, asynchronous RMSProp, 9 hyperparameter settings with 4 runs each. KL_2col and KL+ent_2col learn faster and reach higher final performance with better hyperparameter robustness on Maze and Navigation; on Laser-tag the single-column Distral variant does better. Overall Distral does not significantly beat independent A3C but clearly outperforms multitask A3C.

## Practical use

Useful for understanding how regularizing in policy space rather than parameter space enables stable multitask/transfer RL; the report includes the objective derivation, analysis of the entropy term's exploration-transfer tradeoff, and implementation and hyperparameter details for seven algorithm variants, which can guide multitask RL design or reproduction.

## Evidence and limitations

Results rely on 2017-era A3C baselines and DeepMind Lab environments with limited task scale (4–8 tasks per experiment); Distral does not beat single-task A3C on Laser-tag. Hyperparameters were selected by area under the curve, and the report itself notes unrealized directions such as annealing or adaptive adjustment of the entropy term; conclusions may not generalize to other environments or later algorithms.

[Source](https://arxiv.org/pdf/1707.04175)
