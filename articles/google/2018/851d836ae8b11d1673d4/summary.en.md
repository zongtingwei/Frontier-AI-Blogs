---
article_id: 851d836ae8b11d1673d4
source_content_hash: e1650da35c363bb59eaeb880c558fb958b5d269787367b760448871d841205e7
source_summary_hash: c04f5e3bdab5362f8a29ed4571e6a34c052939c2a758c63fc5f4337f1851697e
generated_at: '2026-11-16T15:50:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We propose a transfer frame- work for the scenario where the reward
  function changes between tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 46cae1c142d669e58dca5f016a035230ea2714af85449997b02ad0e8a491a654
---

# Successor Features for Transfer in Reinforcement Learning

This DeepMind paper (arXiv:1606.05312, NIPS 2017) proposes a transfer framework for RL settings where reward functions vary across tasks but environment dynamics stay fixed. It builds on two ideas: successor features, which extend Dayan's successor representation to continuous spaces with function approximation by expressing the value function as the inner product of ψ^π(s,a) and a task weight vector w, decoupling dynamics from reward; and generalized policy improvement (GPI, Theorem 1), which extends Bellman policy improvement from a single policy to a set of policies by taking the max greedy value over previous optimal policies on the new task. Theorem 2 gives a performance lower bound—loss bounded by 2φmax·min_j‖wi−wj‖/(1−γ)+2ε/(1−γ)—formalizing that performance on similar seen tasks is good. In a four-room continuous navigation domain with rewards changing every 20000 steps across 250 tasks (weights uniformly sampled from [−1,1]^3), Q-learning-based SFQL achieved over 100% higher average return than PRQL (which itself was ~100% above QL); in a MuJoCo two-joint arm reacher domain trained on 4 goals and tested on 8 unseen goals, DQN-based SFDQN nearly matched the normalized performance of individually trained DQNs on test tasks (30 runs, standard errors in figures). The paper also shows SFQL degrades smoothly with pseudo-features and noise added to φ̃.

## Practical use

Useful for understanding successor-feature-based cross-task transfer and its guarantees: Theorems 1–2 derive performance bounds applicable to designing policy reuse and skill library selection in multi-task RL (e.g., storing ψ̃ when ‖wi−wj‖ is below a threshold). Appendix B provides full SFQL, PRQL, and QL pseudocode with hyperparameter choices (e.g., 10×10 Gaussian basis, σ=0.1, ε=0.15), and Appendix C ablations help separate the contributions of GPI versus the decoupled representation—making it a practical reference for implementing SF-style transfer algorithms.

## Evidence and limitations

The theoretical guarantees apply only to task families Mφ where rewards decompose linearly as φ(s,a,s0)ᵀw with unchanged dynamics; the bound depends on φmax, task weight distances, and approximation error ε, so the choice of φ determines whether the bound is practical. Experiments are limited to small-scale simulations (four-room navigation with linear approximation relying on task-switch signals, and a 12-goal reacher domain with 4 training goals); SFDQN assumes the environment provides a one-hot task vector w and some experiments use hand-crafted φ; no image inputs or real robots were tested, and PRQL/QL baselines used best configurations from a limited grid search with results averaged over 30 runs.

[Source](https://arxiv.org/pdf/1606.05312)
