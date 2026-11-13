---
article_id: 29d9036eedf2ce0e8bad
source_content_hash: bb85fedc3dc47fee7048dd910e991ff52dca82236951f7c97760005b58425da3
source_summary_hash: b89e505a4c52e44dd5dcf16f80c740597ec887fba86ddf8e292e252a97a48a4a
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The objective under this formulation is to maximize the expected total
  discounted reward
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 5a54c71558b1f06184d8a14511778675fdf601df6479ad10d48f9a6392dfef0c
---

# RL²: Training a Fast Adaptation Algorithm through Slow Reinforcement Learning

RL² encodes a fast reinforcement learning algorithm in a recurrent neural network: an outer loop slowly updates GRU weights with TRPO, while an inner loop receives observations, actions, rewards, and termination flags and accumulates experience in hidden state, retaining memory across episodes of the same task, resetting it between tasks, and optimizing total discounted reward over the entire trial. Evaluation covers random multi-armed bandits, tabular MDPs with 10 states and 5 actions, and ViZDoom visual mazes; bandit performance is generally close to hand-designed baselines but scores 438.9 versus Gittins' 463.7 with 50 arms and 500 interactions, while tabular-task advantages at fewer episodes reverse as the number of episodes increases. Visual experiments train on 5×5 mazes and test on independently generated mazes and 9×9 mazes; in the best run, mean successful-trajectory length falls from 52.4 in the first episode to 39.1 in the second for small mazes, and from 180.1 to 151.8 for large mazes, demonstrating use of prior experience, although initialization effects are substantial and goal locations are sometimes forgotten, with outer-loop optimization identified as the current bottleneck.

## Practical use

The work provides a concrete framework for studying adaptation with limited interaction by separating cross-task weight learning from within-task hidden-state updates. Cumulative reward, short and long interaction budgets, and trajectory changes across episodes offer ways to assess exploration and exploitation.

## Evidence and limitations

Results concern specified task distributions and simulated environments, and provide no guarantee of generalization or optimality on arbitrary new tasks. Visual results come from the best of multiple runs rather than average training performance, and fast adaptation does not imply inexpensive outer-loop training.

[Source](https://arxiv.org/pdf/1611.02779)
