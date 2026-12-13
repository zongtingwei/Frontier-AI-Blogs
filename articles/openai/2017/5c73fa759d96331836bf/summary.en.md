---
article_id: 5c73fa759d96331836bf
source_content_hash: 7aa81fbe91c41b99dc567ff286611ad268f4c0b6b09173db8788643703bad821
source_summary_hash: 76f7dade835f014bc043a1c4500a56b19c7997ebf5b2cf15642b51f2949274b1
generated_at: '2026-12-13T13:06:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we propose a novel objective function that enables multiple epochs
  of minibatch updates
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:05+00:00'
  input_hash: 590fd18616348001d1522d872456ac0a047a0801e4896d9cbe7dac507347bcb0
---

# Proximal Policy Optimization Algorithms

OpenAI's John Schulman et al. propose the PPO family of policy gradient methods, centered on a clipped surrogate objective LCLIP that clips the probability ratio rt(θ) to [1−ε, 1+ε] (e.g., ε=0.2) and takes the minimum of clipped and unclipped objectives, forming a pessimistic bound on policy performance. This allows multiple epochs of minibatch updates on the same sampled data, unlike vanilla policy gradient; an adaptive KL-penalty alternative and a combined actor-critic objective with value error, entropy bonus, and clipped GAE are also given. Experiments: on 7 MuJoCo tasks (1M timesteps, averaged over 21 runs), no-clip/no-penalty scored -0.39 while clipping ε=0.2 scored best at 0.82, beating fixed and adaptive KL penalties; PPO beat TRPO, CEM, A2C on nearly all continuous-control tasks and worked on Roboschool 3D humanoid running, turning, and getting-up tasks; on 49 Atari games, PPO beat ACER 30–18 and A2C 1 by full-game average reward, while by last-100-episode average reward ACER won 28 and PPO 19.

## Practical use

Directly usable to implement or reproduce PPO: the report gives the clipped surrogate derivation, adaptive KL update rules, actor-critic pseudocode, and full hyperparameter tables for MuJoCo, Roboschool, and Atari experiments (e.g., T=2048, 10 epochs, γ=0.99, λ=0.95), easing hyperparameter selection and baseline comparison.

## Evidence and limitations

Results are the authors' 2017 empirical comparisons on specific benchmarks (MuJoCo -v1, Roboschool, the then-current 49 Atari games); sample-efficiency advantages are empirical claims, and the KL penalty underperformed only within the tested tasks and hyperparameter ranges. On Atari, PPO and ACER each win under different metrics, and the report does not cover later environments or larger-scale applications.

[Source](https://arxiv.org/pdf/1707.06347)
