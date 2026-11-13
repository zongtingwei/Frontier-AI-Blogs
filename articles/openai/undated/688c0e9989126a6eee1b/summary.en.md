---
article_id: 688c0e9989126a6eee1b
source_content_hash: 323d00a89319bd57116b1d0220a0c919a7f2dfcaf42fde925a844abbaf019341
source_summary_hash: f67e2a0cfa2d6c8411d58af45a0fdc095c0c69b8b9eed7dbe7c827c27def0e5f
generated_at: '2026-11-13T15:31:31+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: our ES implementation only needs to communicate scalars
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 807a4505418b56469098bc9f64e422f43a1c5ae1a64064989cf5cd64ddeb900a
---

# Evolution Strategies as a Scalable Alternative to Reinforcement Learning: Technical Report

The report explores Evolution Strategies (ES), a black-box optimization algorithm, as an alternative to MDP-based Q-learning and policy-gradient methods: it applies isotropic Gaussian perturbations to policy parameters and stochastic gradient ascent using a score-function estimator, requiring only scalar returns from complete episodes rather than backpropagation or value-function approximation, with virtual batch normalization improving Atari exploration reliability alongside antithetic sampling, rank-based fitness shaping, and weight decay. Shared random seeds allow each worker to communicate only scalars, enabling near-linear parallel speedups: training took about one hour per Atari game on 720 Amazon EC2 CPUs, while the MuJoCo 3D Humanoid walking task was solved in under 10 minutes on 1,440 CPU cores. ES matched A3C’s final performance on most Atari games using 3–10 times as much data, performing better on 23 games and worse on 28, and matched TRPO’s final policy performance on MuJoCo with no more than 10 times the samples while achieving up to three times better sample efficiency in simple environments; the report also analyzes variance advantages of smoothing in parameter space rather than policy gradients’ action-space smoothing and demonstrates invariance to the frame-skip parameter.

## Practical use

The report explains how to parallelize black-box optimization at scale for neural-network policy training and when ES may be useful relative to policy gradients, including long episodes, delayed rewards, and settings without a value function. Algorithms 1 and 2 and the parallel implementation details provide practical references.

## Evidence and limitations

Results cover MuJoCo continuous control and 51 Atari 2600 games, with Atari scores based on deterministic-policy evaluation averaged over 10 reruns and comparisons limited to DQN, A3C, and HyperNEAT results reported at the time. ES was less sample-efficient than A3C and was not validated in supervised learning; the report notes that random finite-difference methods can require a number of steps growing linearly with parameter dimension in the worst case, with practical performance depending on the problem’s intrinsic dimensionality.

[Source](https://arxiv.org/pdf/1703.03864)
