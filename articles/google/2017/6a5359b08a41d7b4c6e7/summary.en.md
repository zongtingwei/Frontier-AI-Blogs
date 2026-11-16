---
article_id: 6a5359b08a41d7b4c6e7
source_content_hash: f69e9e035f6ec1150eed202adf6bf90c27b7f3fcfc7b1a452a11a91b3f1cdb1d
source_summary_hash: 49290e1fc43ad507881f379385d671c613d97cae853bd6074488214e98def7ba
generated_at: '2026-11-16T15:50:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'we propose to share a “distilled” policy that captures common behaviour

  across tasks'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: de1cdc72c40243e6c754ce19f8217f060a83f64ad4a8647c17f2dcfc1cd26d69
---

# Distral: Robust Multitask Reinforcement Learning

Distral (Distill & transfer learning) is a multitask RL framework that shares a distilled policy π0 rather than network parameters: each task policy is KL-regularized toward the shared distilled policy, which is updated as the centroid of the task policies, all derived from a joint objective. The objective combines expected return with KL and entropy regularization (coefficients α, β); the entropy term prevents task policies from converging prematurely to greedy behavior, preserving exploration when rewards are sparse. In the tabular case the authors alternate soft Q-learning with policy distillation, in the deep case they use a joint stochastic policy-gradient update, and they propose a two-column parameterization to speed transfer. Experiments first validate in a two-room gridworld that the distilled policy learns robust corridor-crossing behavior, then compare against three A3C baselines on three DeepMind Lab 3D task suites (8 Maze, 4 Navigation, 8 Laser-tag), using 32 workers per task, asynchronous RMSProp, 9 hyperparameter settings with 4 runs each. KL_2col and KL+ent_2col learn faster and reach higher final performance with better hyperparameter robustness on Maze and Navigation; on Laser-tag the single-column Distral variant does better. Overall Distral does not significantly beat independent A3C but clearly outperforms multitask A3C.

## Practical use

Useful for understanding how regularizing in policy space rather than parameter space enables stable multitask/transfer RL; the report includes the objective derivation, analysis of the entropy term's exploration-transfer tradeoff, and implementation and hyperparameter details for seven algorithm variants, which can guide multitask RL design or reproduction.

## Evidence and limitations

Results rely on 2017-era A3C baselines and DeepMind Lab environments with limited task scale (4–8 tasks per experiment); Distral does not beat single-task A3C on Laser-tag. Hyperparameters were selected by area under the curve, and the report itself notes unrealized directions such as annealing or adaptive adjustment of the entropy term; conclusions may not generalize to other environments or later algorithms.

[Source](https://arxiv.org/pdf/1707.04175)
